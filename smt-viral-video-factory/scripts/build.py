"""Engine: plan footage, render 9:16 zh/en cuts with labels, subtitles, logo, BGM (ducked) and slogan end card.
Usage (inside batch dir with project.json + specs.py, after tts.py and cards.py):
  python3 <skill>/scripts/build.py plan                 -> plan.json
  python3 <skill>/scripts/build.py render V001 [V002..] -> out/<ID>-<slug>-<lang>-9x16.mp4 + .srt
  python3 <skill>/scripts/build.py check                -> base.mp4 vs plan duration (must not be SHORT)
Render 4-5 videos per call (about 2 min each on 2 vCPU)."""
import json,re,subprocess,sys,os,wave,random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
cfg=common.load('.'); specs=common.specs('.')
FOOT=cfg['footage_dir']; CAT=json.load(open(cfg['catalog'],encoding='utf-8'))
EXCL=set(cfg['exclude_files']); BGM=cfg['bgm']; LANGS=cfg['languages']
TEALA=common.hex2ass(cfg['brand']['teal']); OLIVEA=common.hex2ass(cfg['brand']['olive']); GRAYA=common.hex2ass(cfg['brand']['gray'])
DUR=json.load(open('tts/durations.json')); SR=48000
def run(a):
    r=subprocess.run(a,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-2500:]); raise SystemExit(str(a)[:300])
    return r
def vo(vid,lang,i): return f"tts/{vid}_{lang}{i+1:02d}.mp3"
def shot_dur(v,i,s):
    k=s['kind']
    if k=='triad': return 2.5
    if k=='end': return cfg['end_card']['seconds']
    m=max(DUR.get(vo(v['id'],l,i),0) for l in LANGS)+0.45
    if k=='hook': return max(4.0,m)
    if k=='list': return max(1.45*len(s['labs']),m)
    return max(3.0,m)
# ---------- footage pool
POOL=[]
for c in CAT:
    if not os.path.exists(FOOT+c['file']): continue
    if c.get('quality',2)<cfg['min_quality'] or c['file'] in EXCL: continue
    txt=(c.get('issues','')+' '+c.get('desc','')).lower()
    if any(k.lower() in txt for k in cfg['exclude_issue_keywords']): continue
    if any(k in c.get('orig','') for k in cfg['exclude_orig_substrings']): continue
    for j,w in enumerate(c.get('windows',[])):
        if w['end']-w['start']>=1.2: POOL.append(dict(file=c['file'],tags=set(c.get('tags',[])),start=w['start'],end=w['end'],crop=w.get('crop',[0,0,1,1]),key=f"{c['file']}#{j}"))
GLOBAL={}
def pick(prefs,d,used_video,last):
    prefs=list(prefs)+list(cfg['fallback_tags'])
    for depth in range(len(prefs)+1):
        tags=set(prefs[:depth+1]) if depth<len(prefs) else None
        cands=[p for p in POOL if (tags is None and False) or (tags and p['tags']&tags)]
        cands=[p for p in cands if used_video.get(p['file'],0)<2 and p['key']!=last]
        if not cands: continue
        cands.sort(key=lambda p:(GLOBAL.get(p['key'],0)+0.5*GLOBAL.get(p['file'],0), -(min(p['end']-p['start'],d)), random.random()))
        p=cands[0]; break
    else:
        cands=[p for p in POOL if used_video.get(p['file'],0)<2 and p['key']!=last]
        cands.sort(key=lambda p:(GLOBAL.get(p['key'],0),random.random())); p=cands[0]
    used_video[p['file']]=used_video.get(p['file'],0)+1
    n=GLOBAL.get(p['key'],0); GLOBAL[p['key']]=n+1; GLOBAL[p['file']]=GLOBAL.get(p['file'],0)+1
    L=p['end']-p['start']
    # vary start within window on reuse
    off=min(max(0,L-d),(n*1.7)%max(0.01,L-d+0.01)) if L>d else 0
    speed=1.0 if L>=d else max(L/d,0.6)
    return dict(file=p['file'],start=round(p['start']+off,2),dur=round(d,3),speed=round(speed,3),crop=p['crop'],tags=sorted(p['tags']))
def plan():
    random.seed(cfg['seed']); P={}
    for pth in cfg['avoid_plans']:   # earlier batches: prefer footage they used least
        for sh in json.load(open(pth)).values():
            for s0 in sh:
                for it in s0['items']:
                    k=it['file']; GLOBAL[k]=GLOBAL.get(k,0)+1
    for v in specs.V:
        used={}; last=None; shots=[]
        for i,s in enumerate(v['shots']):
            d=round(shot_dur(v,i,s),2); items=[]
            if s['kind']=='end': shots.append(dict(kind='end',dur=d,items=[])); continue
            prefs=[x[2] for x in s['labs']] if s['kind']=='list' else s['items']
            for pr in prefs:
                it=pick(pr,d/len(prefs),used,last); last=it['file']+str(it['start']); items.append(it)
            shots.append(dict(kind=s['kind'],dur=d,items=items))
        P[v['id']]=shots
    json.dump(P,open('plan.json','w'),indent=1,ensure_ascii=False); print('planned',sum(len(x) for x in P.values()),'shots')
# ---------- render
ENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-an']
def detect(f,s):
    r=subprocess.run(['ffmpeg','-ss',str(s+0.1),'-t','0.5','-i',f,'-vf','cropdetect=24:2:0','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'crop=(\d+):(\d+):(\d+):(\d+)',r); return tuple(map(int,m[-1]))
def seg(it,out,dim=False,zoom=False):
    f=FOOT+it['file']; w,h,x,y=detect(f,it['start']); a,b,c,e=it['crop']
    cw,ch=max(64,int(w*(c-a))//2*2),max(64,int(h*(e-b))//2*2); cx,cy=x+int(w*a),y+int(h*b)
    if cw>ch:
        ncw=int(ch*1.0)//2*2; cx+=(cw-ncw)//2; cw=ncw
    sp=f",setpts={1/it['speed']:.4f}*PTS" if it['speed']<0.999 else ""
    lp=',loop=loop=6:size=32767:start=0' if it['speed']<0.999 else ''
    base=f"crop={cw}:{ch}:{cx}:{cy},setsar=1{lp}{sp}"
    if ch/cw>=1.70:
        fl=f"[0]{base},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
        if zoom: fl+=f",scale=1188:2112,zoompan=z='1+0.08*on/{int(it['dur']*30)}':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30"
    else:
        fl=(f"[0]{base},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];"
            f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2-80")
    if dim: fl+=",boxblur=10:2,eq=brightness=-0.22:saturation=0.7"
    fl+=",format=yuv420p"
    src_t=it['dur']*it['speed']+0.1
    run(['ffmpeg','-y','-ss',str(it['start']),'-t',f'{src_t:.2f}','-i',f,'-filter_complex',fl,'-t',str(it['dur'])]+ENC+[out])
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def srt_ts(t): ms=int(round(t*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def load(p):
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'])
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
def render(vid):
    v=[x for x in specs.V if x['id']==vid][0]; shots=json.load(open('plan.json'))[vid]
    wd=f'work/{vid}'; os.makedirs(wd,exist_ok=True); os.makedirs('out',exist_ok=True)
    segs=[]; k=0
    for s in shots:
        if s['kind']=='end':
            o=f'{wd}/s{k:02d}.mp4'; run(['ffmpeg','-y','-loop','1','-t',str(s['dur']),'-i',f'card_end_{vid}.png','-vf','fps=30,format=yuv420p,fade=in:0:9']+ENC+[o]); segs.append(o); k+=1; continue
        for it in s['items']:
            o=f'{wd}/s{k:02d}.mp4'; seg(it,o,dim=s['kind']=='card',zoom=s['kind']=='hook'); segs.append(o); k+=1
    open(f'{wd}/list.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'{wd}/list.txt','-c','copy',f'{wd}/base.mp4'])
    D=[s['dur'] for s in shots]; ST=[sum(D[:i]) for i in range(len(D))]; T=sum(D); endst=ST[-1]
    for lang in LANGS:
        F='Noto Sans CJK SC' if lang=='zh' else 'Inter'; fs=1.0 if lang=='zh' else 0.86; li=0 if lang=='zh' else 1
        def sty(n,size,al,mv,box=True,back=TEALA,bord=4):
            return f"Style: {n},{F},{int(size*fs)},&H00FFFFFF,&H000000FF,{back if box else '&H00000000'},{back if box else '&H96000000'},-1,0,0,0,100,100,0,0,{3 if box else 1},{18 if box else bord},{0 if box else 2},{al},60,60,{mv},1"
        styles=[sty('TITLE',92,8,300),sty('TRI',110,8,640),sty('TRI2',110,8,840,back=OLIVEA),sty('TRI3',110,8,1040,back=GRAYA),
                sty('LBL',62,8,250),sty('CARD',80,5,0,back=TEALA),sty('NUM',64,8,250),sty('SUB',62 if lang=='zh' else 64,2,330,box=False)]
        ev=[]; srt=[]; voice=np.zeros(int(T*SR)+SR,np.float32)
        for i,(s,sp) in enumerate(zip(v['shots'],shots)):
            t0,t1=ST[i],ST[i]+D[i]; kd=s['kind']
            if kd=='hook': ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},TITLE,,0,0,0,,{{\\fad(150,150)}}{v['title'][li]}")
            if kd=='triad':
                for j,(st,w) in enumerate(zip(['TRI','TRI2','TRI3'],v['triad'][li])): ev.append(f"Dialogue: 1,{ts(t0+0.2+0.7*j)},{ts(t1)},{st},,0,0,0,,{{\\fad(100,100)}}{w}")
            if kd=='normal' and s.get('lab'): ev.append(f"Dialogue: 1,{ts(t0+0.15)},{ts(t1-0.05)},LBL,,0,0,0,,{{\\fad(120,120)}}{s['lab'][li]}")
            if kd=='card': ev.append(f"Dialogue: 1,{ts(t0+0.2)},{ts(t1-0.05)},CARD,,0,0,0,,{{\\fad(150,150)}}{s['card'][li]}")
            if kd=='list':
                n=len(s['labs']); dd=D[i]/n
                for j,lb in enumerate(s['labs']): ev.append(f"Dialogue: 1,{ts(t0+j*dd)},{ts(t0+(j+1)*dd-0.03)},NUM,,0,0,0,,{j+1}  {lb[li]}")
            if not s.get(lang): continue
            p=vo(vid,lang,i); d=DUR[p]; st=t0+0.15; a=load(p); kk=int(st*SR); voice[kk:kk+len(a)]+=a[:len(voice)-kk]
            if kd=='end': continue
            text=s[lang]
            parts=[x for x in re.split(r'(?<=[.!?:])\s+',text) if x.strip()] if lang=='en' else [x for x in re.split(r'(?<=[，。：；？、])',text) if x.strip()]
            lim=15 if lang=='zh' else 42; merged=[]
            for x in parts:
                if merged and len(merged[-1])+len(x)<=lim: merged[-1]+=(' ' if lang=='en' else '')+x
                else: merged.append(x)
            tot=sum(len(x) for x in merged); c=st
            for x in merged:
                dd=d*len(x)/tot; xx=x.rstrip('，。；、') if lang=='zh' else x
                ev.append(f"Dialogue: 0,{ts(c)},{ts(c+dd)},SUB,,0,0,0,,{xx}"); srt.append((c,c+dd,xx)); c+=dd
        ass=("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
             +"\n".join(styles)+"\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+"\n".join(ev)+"\n")
        open(f'{wd}/subs_{lang}.ass','w').write(ass)
        name=f"{vid}-{v['slug']}-{lang}"
        open(f'out/{name}.srt','w').write("".join(f"{n}\n{srt_ts(a)} --> {srt_ts(b)}\n{x}\n\n" for n,(a,b,x) in enumerate(srt,1)))
        x=np.clip(voice[:int(T*SR)],-1,1)
        with wave.open(f'{wd}/voice_{lang}.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
        vfc=(f"[1]scale=260:-1[lg];[0][lg]overlay=40:60:enable='lt(t,{endst:.2f})'[v1];[v1]subtitles={wd}/subs_{lang}.ass:fontsdir={cfg['fonts_dir']}[v];")
        L=cfg['loudness']
        if BGM:
            fc=vfc+(f"[2]aresample=48000,asplit=2[vo][sc];[3]aresample=48000,atrim=0:{T:.2f},afade=t=in:d=1.5,afade=t=out:st={T-2.5:.2f}:d=2.5,volume={cfg['bgm_volume']}[m];"
                f"[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=600[md];[vo][md]amix=inputs=2:normalize=0,loudnorm=I={L}:TP=-1.5:LRA=11,volume=2.5dB,alimiter=limit=0.89[a]")
            ain=['-stream_loop','-1','-i',BGM]
        else:
            fc=vfc+f"[2]loudnorm=I={L}:TP=-1.5:LRA=11,volume=3dB,alimiter=limit=0.89,aresample=48000[a]"; ain=[]
        tmp=f'/tmp/{name}.mp4'
        run(['ffmpeg','-y','-i',f'{wd}/base.mp4','-i','logo_corner.png','-i',f'{wd}/voice_{lang}.wav']+ain+['-filter_complex',fc,'-map','[v]','-map','[a]',
             '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-t',f'{T:.2f}',tmp])
        run(['cp',tmp,f'out/{name}-9x16.mp4']); os.remove(tmp)
        print(name,round(T,1))
def check():
    P=json.load(open('plan.json')); bad=0
    for vid,sh in P.items():
        f=f'work/{vid}/base.mp4'
        if not os.path.exists(f): print(vid,'not rendered'); continue
        b=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
        p=sum(s['dur'] for s in sh); ok=b>=p-0.3; bad+=not ok
        print(vid,round(b,2),round(p,2),'OK' if ok else 'SHORT - re-render')
    return bad
if __name__=='__main__':
    if sys.argv[1]=='plan': plan()
    elif sys.argv[1]=='check': sys.exit(1 if check() else 0)
    else:
        for v in sys.argv[2:]: render(v)
