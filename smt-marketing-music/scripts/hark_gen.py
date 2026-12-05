#!/usr/bin/env python3
"""CPU-friendly ACE-Step 1.5 wrapper (DiT-only, turbo, no 5Hz LM).

usage: hark_gen.py --caption "..." [--lyrics-file f | --instrumental] --duration 60 --out out.mp3 [--bpm 120 --key "C Major" --seed 42]
"""
import argparse, os, sys, time, shutil, glob, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
torch_threads = int(os.environ.get("ACE_THREADS", os.cpu_count() or 2))


class _NoMmapSafeOpen:
    """Drop-in for safetensors.safe_open that reads each tensor with pread (no mmap)."""
    _DT = None
    def __init__(self, filename, framework="pt", device="cpu"):
        import json, struct, torch
        if _NoMmapSafeOpen._DT is None:
            _NoMmapSafeOpen._DT = {"BF16": torch.bfloat16, "F16": torch.float16, "F32": torch.float32,
                "F64": torch.float64, "I64": torch.int64, "I32": torch.int32, "I16": torch.int16,
                "I8": torch.int8, "U8": torch.uint8, "BOOL": torch.bool}
        self.fn = str(filename); self.device = device
        with open(self.fn, "rb") as fh:
            n = struct.unpack("<Q", fh.read(8))[0]
            hdr = json.loads(fh.read(n))
        self.base = 8 + n
        self.meta = hdr.pop("__metadata__", None)
        self.hdr = hdr
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def metadata(self): return self.meta
    def keys(self): return list(self.hdr.keys())
    def offset_keys(self): return self.keys()
    def get_tensor(self, k):
        import torch
        info = self.hdr[k]; a, b = info["data_offsets"]
        with open(self.fn, "rb") as fh:
            fh.seek(self.base + a); buf = bytearray(fh.read(b - a))
        dt = self._DT[info["dtype"]]
        t = torch.frombuffer(buf, dtype=dt) if len(buf) else torch.empty(0, dtype=dt)
        t = t.reshape(info["shape"])
        return t if self.device in ("cpu", None) else t.to(self.device)
    def get_slice(self, k):
        outer = self
        class _S:
            def get_dtype(s): return outer.hdr[k]["dtype"]
            def get_shape(s): return list(outer.hdr[k]["shape"])
            def __getitem__(s, idx): return outer.get_tensor(k)[idx]
        return _S()

def _no_mmap_patch():
    """JuiceFS/FUSE mmap pages can raise SIGBUS under memory pressure: copy weights into RAM."""
    import torch, transformers.modeling_utils as mu, safetensors.torch as st
    orig = mu.load_state_dict
    def load_state_dict(*a, **k):
        sd = orig(*a, **k)
        for key in list(sd.keys()):
            t = sd[key]
            if isinstance(t, torch.Tensor) and t.device.type == "cpu":
                sd[key] = t.clone()
        return sd
    mu.safe_open = _NoMmapSafeOpen
    orig_lf = st.load_file
    def load_file(filename, device="cpu"):
        if device in ("cpu", None):
            with open(filename, "rb") as fh:
                return st.load(fh.read())
        return orig_lf(filename, device=device)
    st.load_file = load_file
    try:
        import diffusers.models.model_loading_utils as dl
        dl.safetensors.torch.load_file = load_file
    except Exception:
        pass

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--caption", required=True)
    ap.add_argument("--lyrics-file")
    ap.add_argument("--instrumental", action="store_true")
    ap.add_argument("--duration", type=float, default=60)
    ap.add_argument("--bpm", type=int, default=None)
    ap.add_argument("--key", default="")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--steps", type=int, default=8)
    ap.add_argument("--device", default=os.environ.get("ACE_DEVICE", "auto"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    import torch
    torch.set_num_threads(torch_threads)
    if os.environ.get('ACE_NO_MMAP','1')=='1':
        _no_mmap_patch()
    from acestep.handler import AceStepHandler
    from acestep.llm_inference import LLMHandler
    from acestep.inference import GenerationParams, GenerationConfig, generate_music
    dev = a.device
    if dev == "auto":
        dev = "cuda" if torch.cuda.is_available() else "cpu"
    t0 = time.time()
    try:
        from acestep.core.generation.handler import init_service_loader as isl
        import gc, ctypes
        cls = [getattr(isl, n) for n in dir(isl) if hasattr(getattr(isl, n), "_apply_dit_quantization")][0]
        _oq = cls._apply_dit_quantization
        def _q(self, quantization):
            _oq(self, quantization)
            gc.collect()
            try: ctypes.CDLL("libc.so.6").malloc_trim(0)
            except Exception: pass
            import resource
            print("after-quant maxrss MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024, flush=True)
            print(open('/proc/self/status').read().split('VmRSS:')[1].split('\n')[0], flush=True)
        cls._apply_dit_quantization = _q
    except Exception as e:
        print("quant hook failed", e)
    try:
        from acestep.core.generation.handler import vae_decode as vd
        vcls = [getattr(vd, n) for n in dir(vd) if hasattr(getattr(vd, n), "tiled_decode")][0]
        def _td(self, latents, chunk_size=None, overlap=64, offload_wav_to_cpu=None):
            import torch
            torch.save(latents.detach().to("cpu", torch.float32).clone(), os.environ["ACE_LATENT_OUT"])
            print("LATENTS_SAVED", tuple(latents.shape), flush=True)
            os._exit(0)  # stage 2 decodes in a fresh, small process
        vcls.tiled_decode = _td
    except Exception as e:
        print("vae hook failed", e)
    try:
        from acestep.core.generation.handler.service_generate_execute import ServiceGenerateExecuteMixin as _SG
        _oe = _SG._execute_service_generate_diffusion
        def _ex(self, *a, **k):
            import gc, ctypes
            if os.environ.get("ACE_FREE_TEXT_ENCODER", "1") == "1" and getattr(self, "text_encoder", None) is not None:
                self.text_encoder = None  # embeddings are already computed
                gc.collect()
                try: ctypes.CDLL("libc.so.6").malloc_trim(0)
                except Exception: pass
            return _oe(self, *a, **k)
        _SG._execute_service_generate_diffusion = _ex
    except Exception as e:
        print("encoder hook failed", e)
    dit = AceStepHandler()
    msg = dit.initialize_service(project_root=ROOT, config_path="acestep-v15-turbo", device=dev, quantization=os.environ.get("ACE_QUANT") or None)
    print("init:", msg if isinstance(msg, str) else msg, f"{time.time()-t0:.0f}s", flush=True)
    llm = LLMHandler()  # not initialized -> DiT-only
    lyrics = "[Instrumental]" if a.instrumental else open(a.lyrics_file, encoding="utf-8").read()
    p = GenerationParams(caption=a.caption, lyrics=lyrics, instrumental=a.instrumental,
                         duration=a.duration, bpm=a.bpm, keyscale=a.key, vocal_language="en",
                         inference_steps=a.steps, shift=3.0, seed=a.seed, thinking=False,
                         use_cot_metas=False, use_cot_caption=False, use_cot_language=False)
    c = GenerationConfig(batch_size=1, audio_format="wav", use_random_seed=False, seeds=[a.seed])
    tmp = a.out + ".d"
    os.makedirs(tmp, exist_ok=True)
    t1 = time.time()
    r = generate_music(dit, llm, p, c, save_dir=tmp)
    print("ERROR generation returned without latent hook", getattr(r, "error", None)); sys.exit(1)


def decode(latent_path, out, chunk=64, overlap=16):
    """Stage 2: decode saved DiT latents with the Oobleck VAE only (~1 GB RAM)."""
    import torch, numpy as np, soundfile as sf, subprocess
    torch.set_num_threads(torch_threads)
    from diffusers import AutoencoderOobleck
    vae = AutoencoderOobleck.from_pretrained(os.path.join(ROOT, "checkpoints", "vae"), torch_dtype=torch.float32).eval()
    lat = torch.load(latent_path)
    T = lat.shape[-1]; pieces = []; ratio = None
    with torch.inference_mode():
        pos = 0
        while pos < T:
            a0 = max(0, pos - overlap); b0 = min(T, pos + chunk + overlap)
            w = vae.decode(lat[..., a0:b0]).sample
            if ratio is None:
                ratio = w.shape[-1] / (b0 - a0)
            s0 = int(round((pos - a0) * ratio)); e0 = s0 + int(round((min(T, pos + chunk) - pos) * ratio))
            pieces.append(w[..., s0:e0].cpu()); pos += chunk
    wav = torch.cat(pieces, dim=-1)[0].float()
    peak = wav.abs().max()
    if peak > 1.0:
        wav = wav / peak
    tmpwav = out + ".wav"
    sf.write(tmpwav, wav.numpy().T, 48000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpwav, "-codec:a", "libmp3lame", "-b:a", "320k", out], check=True)
    os.remove(tmpwav)


def driver():
    import subprocess
    if "--stage-decode" in sys.argv:
        i = sys.argv.index("--stage-decode"); decode(sys.argv[i + 1], sys.argv[i + 2]); return
    if os.environ.get("ACE_STAGE") == "gen":
        main(); return
    out = sys.argv[sys.argv.index("--out") + 1]
    lat = out + ".latents.pt"
    env = dict(os.environ, ACE_STAGE="gen", ACE_LATENT_OUT=lat)
    env.setdefault("ACESTEP_CPU_DTYPE", "bf16"); env.setdefault("ACE_QUANT", "int8_weight_only"); env.setdefault("ACESTEP_GENERATION_TIMEOUT", "7200")
    t0 = time.time()
    r = subprocess.run([sys.executable, __file__] + sys.argv[1:], env=env)
    if r.returncode != 0 or not os.path.exists(lat):
        print("ERROR stage 1 failed", r.returncode); sys.exit(1)
    t1 = time.time()
    r = subprocess.run([sys.executable, __file__, "--stage-decode", lat, out])
    if r.returncode != 0:
        print("ERROR stage 2 failed"); sys.exit(1)
    os.remove(lat)
    import shutil; shutil.rmtree(out + ".d", ignore_errors=True)
    print(f"OK {out} dit {t1-t0:.0f}s vae {time.time()-t1:.0f}s", flush=True)


if __name__ == "__main__":
    driver()
