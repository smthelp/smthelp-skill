# examples/ - one folder per finished product kit (PUBLIC)
Made with `scripts/export_example.py <kit> examples/<product>` (+ `--keep-model` when the model column is printer/machine
fit text, + `--poster <png>` for small JPG previews). The export gate fails on supplier / shop names, listing ids and CNY amounts.
Never copy facts.md, quote/, sources/, extract/, assets/ or out/ binaries here.

| folder | product | source | what to learn from it |
|---|---|---|---|
| squeegee/ | SMT printer squeegees, all brands | Taobao, 1 shop | keep original printer models as fit text; lowest_variant pricing |
| wiping-paper/ | stencil wiping paper rolls | Taobao, 10 shops | read the size meaning (core x width x length); code from dimensions |
| ai-splicing-tape/ | AI radial splicing tape | Taobao/Tmall, 8 shops | keep SM's existing codes; colour vs material in the name; no quote until basis given |
| pcb-magazine-rack/ | SMT PCB ESD magazine rack | Taobao, 13 shops | SM code family S66xx from Jason; per_sku price with only 1 SKU priced; other shops = custom versions; single-file landing with base64 videos |
| jumper-forming-machine/ | SM-500 / SM-506 jumper wire forming machines | 1688, 9 shops + SM catalogue | SM catalogue first; live 1688 SKU prices; custom versions SM-500-C-*; posters; generic landing builder (page_hooks) |

Each v2 folder: kit.yaml (price basis blanked), models_public.py, spec.json (PPT), video-promo/short.json, en_strings.py +
make_product.py (landing), copy pack TXT, YouTube SEO TXT, STATUS.example.md; jumper also posters.json + poster previews.
