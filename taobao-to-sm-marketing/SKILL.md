---
name: taobao-to-sm-marketing
description: 把淘宝/天猫/1688 商品页（PDF 或链接，可多家店铺）+ 一个主题，转换成 Southern Machinery 统一品牌风格的英文营销全套物料：事实表与 SKU 表、文案 TXT+PDF、17 页 PPT(+PDF)、单文件 7 语言 HTML 落地页（内嵌宣传片与 Shorts）、宣传片 + Shorts + 字幕 + YouTube SEO、海报图片（社媒/竖版/A4 打印 PDF），以及唯一带价格的 USD 报价单。Use when Jason sends Taobao / Tmall / 1688 product pages (PDF or links) with a product name or theme and asks for SM-branded marketing copy, a full kit, any single output, or a quote based on a named shop's prices.
version: 2.0.0
triggers:
  - 淘宝 / 天猫 / 1688 商品页 PDF 或链接 + "转换为 Southern Machinery 品牌风格营销文案 / 全套物料"
  - 多家店铺同类商品合并成一套 SM 型号 + 物料
  - 按某店铺价格（lowest_variant / per_sku）出 USD 报价
  - 只要其中一项：文案、PPT、落地页、视频、海报、报价
  - "Taobao/1688 page -> SM marketing kit", "make the full kit", "single-file landing page with embedded videos"
metadata:
  version: 2.0.0
  updated: 2026-12-09
  owner: Jason Wu / Southern Machinery
  depends_on: smt-brand-kit (brand assets, video engine), smt-product-ppt-rebrand (PPT, patched validator via scripts/patch_pptr.sh), smt-product-landing-page (page builder + check_page)
  learned_from: squeegee, wiping paper, stencil rack (2026-11-19); AI splicing tape (11-20); PCB magazine rack (11-21); SM-500/506 jumper forming machines (12-09)
---

# 淘宝/天猫/1688 源素材 → Southern Machinery 营销物料（v2）

一个产品 = 一个 kit 文件夹。事实只写一次（`facts.md` + `models.py`），文案只写一次（copy TXT），所有渲染器（PPT、视频、落地页、海报、报价）都从这两处取数和取句子；一个检查门（`scrub_check.py`）保证没有供应商痕迹；价格永远只在 `out/quote/`。Jason 以后只给 **源素材 + 主题**（要报价时再给 **价格依据**），按本流程即可复现同等质量。

所有路径相对本 skill 目录；仓库克隆默认 `/workspace/repos/smthelp-skill`（或环境变量 `SMTHELP_SKILL_REPO`）。对外发送、上传 Drive、推送 GitHub 都要 Jason 明确同意。

---

## 1. 触发条件

**用：**
- Jason 发来淘宝/天猫/1688 商品页（浏览器“打印为 PDF”或链接，常附 MP4）+ 产品名/主题，要 SM 品牌营销文案、全套物料或其中任意一项。
- 同类商品多家店铺（8-13 家常见）→ 合并成一套 SKU / 型号，原机型文字（DEK / MPM / Panasonic …）保留为兼容标识。
- 要按“某家店铺的价格”出 USD 报价。

**不用：**
- 供应商自己的说明书/规格书/PPT（不是电商页）→ `smt-brand-kit`。
- 只改已有 SM PPT 模板 → `smt-product-ppt-rebrand`；只做客户评估页 → `smt-evaluation-web-page`。
- 一个 PDF 里是完全不同的品类（例：料架 kit 里混入的“链爪”）→ 单独开 kit 或问 Jason，不混进当前 kit。

开工前最多问 Jason 两件事（其余用默认值）：① SM 编码规则 / 英文产品名（若 SM 已有编码族就直接用并说明）；② 要报价时的价格依据（店铺 + 规则）。其他待确认点做完 Phase 1 一次性列给他。

## 2. 输入规范

| 输入 | 必需 | 规则 |
|---|---|---|
| 源素材 | 是 | 淘宝/天猫/1688 PDF（文件名含店铺/商品 id，原样放 `sources/`）、MP4、或链接（登录墙时以 Jason 的 PDF 为准）。每家店给一个 tag：A、B、C…；SM 自有资料 tag `SM`/`SM1..` |
| 主题 / 产品名 | 是 | Jason 的一句话角度 → `kit.yaml product.theme`；英文名 + slug（`SM-<SEO-Words>`，= 所有输出文件名前缀） |
| SM 自有资料 | 有就用 | SM 目录 PDF、smthelp.com 页面、旧 PPT、SM 视频。**优先级：SM 自有 > 主供应商（价格依据店）> 其他店**。SM 编码、参数以 SM 目录为准，供应商数值不同 → 冲突表 |
| 编码规则 | Jason 定 | 先沿用 SM 现有编码族（例：S66xx、SCT-xxxxxx、SM-500/506）；新编码按 Jason 规则；推导出的建议码在 models.py 里写 `[待确认]`，对外显示 “code to be confirmed” |
| 价格依据 | 报价时必需 | 店铺 tag + 规则：`lowest_variant`（卡片最低价）或 `per_sku`（逐规格价）+ 读取方式：`pdf` 或 `live_page`。1688 PDF 常无逐 SKU 价 → 用浏览器读实时 SKU 面板（数量 1，记录读取日期），“定金 / 运费 / 样品” SKU 不是产品 |
| 价格公式 | 默认 | USD = round(CNY × 2 ÷ 6.6)，整数美元；只有 Jason 改才改（写进 kit.yaml pricing） |
| 定制款规则 | 默认 | 其他店铺与主产品不同的机型/规格 = SM **定制款**（status `custom`），编码 `<前缀>-C-*` `[待确认]`，**不报价**，文案写 “made to order, quoted per project” |
| 联系方式 | 默认 | www.smthelp.com · info@smthelp.com · WhatsApp +86 136 0256 2576 |
| 要哪些输出 | 默认全套 | `kit.yaml outputs.*` 关掉不要的 |

缺价格依据：照常做营销物料；`models.py` 的 cny 保持 None，`make_quote.py` 拒绝渲染；在待确认清单里问一句。

## 3. 输出规范（kit 内，`<slug>` = kit.yaml product.slug）

| 输出 | 文件 | 验收标准 |
|---|---|---|
| 事实表（内部） | `facts.md` | 每条事实带来源 tag；冲突写 “to be confirmed”；供应商名/店铺/商品 id/CNY 只出现在 facts.md 与 models.py |
| SKU 表（内部） | `models.py` | `GROUPS`、`ROWS`（group, code, brand, model 原文, name_en, size, opening=关键参数, cny, status listed/single/table/custom, src, note）、`usd()`；`python3 models.py` 能列出全部行 |
| 文案 | `out/copy/<slug>-Marketing-Copy-EN.txt` + `.pdf` | 13 段（`COPY-TEMPLATE.md`）：标题、pitch、FAB、对比、规格、定制款、应用、FAQ、LinkedIn、EDM、WhatsApp、SEO、联系；PDF 由 `tools/render_copy_pdf.py` 生成（默认不含 OPEN POINTS 段） |
| PPT | `out/<SEO-Name>-Southern-Machinery.pptx` + `.pdf` + `.qa.json` | 17 页；patched ppt-rebrand `run.py` 输出 PASS；兼容品牌在 `meta.allow_brands`；PDF 渲染后逐页看（页脚、溢出、图片） |
| 视频 | `out/video/<slug>-Promo-EN.mp4`（60-95 s，1920×1080）、`<slug>-Shorts-EN.mp4`（20-26 s，1080×1920）、各自 `-clean.mp4`、`.srt`、`-scenes.json` | ffprobe：时长在范围内、有 AAC 音轨；烧录字幕 + 干净版；片尾 www.smthelp.com；抽 6-10 帧目检（无水印/中文/人脸/供应商 logo） |
| YouTube SEO | `out/video/<slug>-YouTube-SEO-EN.txt` | Promo 3 个标题、描述、章节（每段 ≥ 10 s，从 scenes.json 取时间）、标签、hashtag、联系行；Shorts 标题 + 描述 |
| 落地页 | `out/landing/<seo-file>.html` + `out/<slug>-Landing-Page.zip` | **单个 HTML 文件**：7 语言（en es pt fr ar ru zh，ar = rtl）、图片 base64、宣传片 + Shorts 以 base64 内嵌（720/480 px CRF 28，通常 4-6 MB）、选型表（无价格）、FAQ、计算器、JSON-LD；`check_page.py` 嵌入前后都 OK；`shot.py en ar` 截图无横向滚动、无坏图；默认不含 “Open points” 段 |
| 海报（新） | `out/posters/<slug>-Poster-<id>-social.png`（1080×1350）、`-story.png`（1080×1920）、`-a4.png`（2480×3508 = 300 dpi）+ `-a4.pdf`、`<slug>-Poster-<id>.texts.json` | `scripts/make_posters.py` 退出码 0：所有文字取自文案 TXT、无价格、无 never-publish 词、无溢出；每张 PNG 目检；SM logo + 联系方式 |
| 报价（唯一带价格） | `out/quote/Southern-Machinery-Price-List-<slug 去掉 SM->-USD.xlsx` + `.pdf` | 只含已定价且非 custom 的行；整数 USD；付款/交期/有效期为 `[to be confirmed]`；不进任何营销物料、不进 zip |
| 状态 | `STATUS.md` | 阶段、检查门勾选、输出列表、待 Jason 确认、反馈记录 |

文件名一律英文 SEO 关键词（产品 + 主要型号/兼容品牌 + Southern-Machinery）；kit.yaml 的 slug 就是文件前缀（不要另起名字）。

## 4. 可配置参数（`kit.yaml`，模板 `config/config.example.yaml`）
`product.name_en / slug / category / code_prefix / theme` · `sources.platform / sm_catalogue / price_shop / price_rule / price_read` · `pricing.markup / fx / incoterm / placeholders` · `brand.contacts / allow_brands / not_affiliated_line` · `outputs.copy / ppt / landing(open_points, zip) / video / seo_txt / posters(formats) / quote` · `quote.title / unit / qno / images / notes` · `paths.repo / pptr` · `delivery.drive_parent / github_push`。所有脚本经 `tools/kitcfg.py` 读取。

## 5. 核心流程

**Phase 0 建 kit**（5 分钟）
```
cd /workspace/repos/smthelp-skill && git fetch -q --depth 1 origin main && git reset -q --hard origin/main
python3 taobao-to-sm-marketing/scripts/new_kit.py <project>/work/<product>-kit --name "<English name>" --slug SM-<Seo-Words> --prefix <SM-XX> --category equipment --platform 1688 --theme "<Jason 原话>"
bash taobao-to-sm-marketing/scripts/patch_pptr.sh            # /workspace/work/pptr，validator 认 meta.allow_brands
```
源文件放 `sources/`。加载依赖 skill：smt-brand-kit、smt-product-ppt-rebrand、smt-product-landing-page。

**Phase 1 核心（串行，先交 Jason 看）**
1. 抽取：已抽取的读 `content.md`；否则 `pdftotext -layout`、`pdftoppm -r 80` 拼页面缩略图、`pdfimages -all` 取原图 → `extract/`、`img/raw/<tag>/`。每家记：店铺（内部）、卡片价、规格/SKU 列表、适配机型、材质/参数、详情图、视频。
2. `facts.md`：合并、按型号/品牌归组；读懂尺寸含义；冲突 → to be confirmed；SM 自有优先。所有店铺名/品牌/型号/电话/商品 id → `config/never_publish.txt`（kit 内）。
3. `models.py`：每 SKU 一行；SM 编码；status；cny 按价格依据（1688 无逐 SKU 价时浏览器读实时页面）。
4. 图片：去 logo/水印/电话/二维码/中文叠字/人脸 → `assets/NN-<描述>.jpg`；SM 目录低清图放大 2-4×（另存 `-4x`）；逐张看。视频：逐段看（0.5-2 s 步长），只留干净片段 → `video-src/c-*.mp4`，`video-src/notes.md` 记来源/裁切/可用于哪句。
5. 文案 TXT（按 `COPY-TEMPLATE.md`）→ `python3 tools/render_copy_pdf.py`。
6. 报价（有依据时）：`python3 quote/make_quote.py [--skip-unpriced]`。
7. `scrub_check.py` OK → 把 Phase 1 结果 + 待确认清单交给 Jason（编码、冲突、价格）。

**Phase 2 渲染（并行，Jason 确认编码后）** —— 三条线同时跑，各自只写自己的 `out/` 子目录，facts/models/copy 只读：
- **PPT**：照 `spec.example.json`（示例见 `examples/*/spec.json`）写 `spec.json`，句子取自文案 → `python3 /workspace/work/pptr/scripts/run.py spec.json assets out --name <SEO-Name>-Southern-Machinery.pptx` → PASS → 渲染 PDF（Drive 或 LibreOffice）逐页看。
- **视频**：`video-promo.json` / `video-short.json`（示例见 examples）→ `python3 tools/make_video_www.py video-promo.json out/video/<slug>-Promo-EN.mp4 --build /tmp/vb-promo`（Shorts 同理）→ ffprobe + 抽帧 → 写 SEO txt（章节时间取 scenes.json）。
- **海报**：`python3 tools/make_posters.py . --draft` 生成 `posters.json` 初稿 → 只用文案 TXT 里的原句填写 → `python3 tools/make_posters.py .` → 看每张 PNG。
- **落地页（与上面并行起步，最后收尾）**：先写 `landing-src/en_strings.py`、`blogs.py`、`make_product.py` CONFIG（去掉 EXAMPLE_FROM）、`tr/<lang>.txt`（6 语言可并行翻译）；**最终 mp4 出来后**再 `bash landing-src/build_all.sh`（嵌入视频）；视频重渲染后必须重建落地页。

**Phase 3 检查门 + 交付**：见第 6 节，全部通过后更新 STATUS.md，把附件（或 Drive 链接，经同意）+ 中文说明 + 待确认清单发给 Jason。

**Phase 4 学习**：Jason 的反馈记进 kit `STATUS.md` 反馈记录；通用的写进本文件第 8 节 + CHANGELOG（第 9 节）；把 kit 导出为 `examples/<product>/`。

## 6. 质量门（每项都要有结果，不跳过）

| 门 | 命令 / 动作 | 通过标准 |
|---|---|---|
| 供应商痕迹 | `python3 scripts/scrub_check.py <kit>` 和 `--visible-text` | 两次都 OK（自动合并 skill 与 kit 的 never_publish；Jason 认可的例外写 `config/scrub_allow.txt`） |
| 价格隔离 | scrub 已查 ¥/CNY/RMB；人工确认 | 价格只在 `out/quote/`，zip/落地页/PPT/海报/视频无价格 |
| PPT | patched `run.py` | `PASS ... (17 slides)`；PDF 渲染逐页目检 |
| 落地页 | `build_all.sh` 内 `check_page.py`（嵌入前后）；`python3 landing-src/shot.py <html> out/landing-qa en ar` | OK；ar `dir rtl`；`hscroll False`；坏图 0；JS 错误无；截图目检 |
| 视频 | `ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height <mp4>` | 时长在范围；有 `audio aac`；抽帧目检 |
| 海报 | `make_posters.py` 退出码 0 | 每张 PNG 目检：文字无溢出/截断，图片不过度放大 |
| 承诺类 | 人工 | 无交期、质保、现货、认证、节省百分比；SM 数字标 “SM catalogue figure”；每个第三方品牌有 not-affiliated 句 |
| 语言 | 人工 | ar / ru 为自译 → 交付时提示母语复核 |

## 7. 硬规则（不可配置）
- 营销物料中不出现：供应商/店铺名、淘宝/天猫/1688/阿里巴巴、¥/CNY/RMB 价格、店铺电话/QQ/微信、商品 id、水印、供应商 logo、供应商型号。
- 不发布：价格（报价单除外）、交期、质保、“现货”、无证据的 CE/RoHS/ISO/专利、“源头工厂/厂家直销”、节省百分比；SM 自有数字注明 “SM catalogue figure, depends on …”。
- 不编造规格、价格、交期、认证、客户案例；缺口写 “to be confirmed”。
- 原厂品牌/机型只作兼容标识，配 not-affiliated 句。
- Jason 的价格公式不改；USD 取整。
- 标题禁用：hook, diagnosis, framework, vehicle, loop, CTA, Dan Koe（中文：钩子、诊断、框架、载体、循环、行动号召）。
- 凭据、供应商联系方式、CNY 价格、供应商名不进 `examples/`（公开）；供应商名只允许出现在 `config/never_publish.txt`。

## 8. 已学规则（来自真实 kit 与 Jason 反馈）
1. 数值不同常是不同机型/版本 → 按版本列出；不确定写 “to be confirmed” 并问（2026-10-15）。
2. 选型表保留原机型文字（2026-11-19 squeegee）；读懂尺寸含义（410×300×10 m = 管长×纸宽×卷长）。
3. 沿用 SM 现有编码族；Jason 的改码一次性替换（料架：G→S、GE→SE，2026-11-21）；颜色与材质分开命名（AI 胶带，2026-11-20）。
4. SM 自有目录优先于供应商（跳线机 SM-500/506，2026-12-09）；1688 PDF 无逐 SKU 价 → 浏览器读实时 SKU 价，定金 SKU 不是产品。
5. 其他店铺的不同产品 = 定制款，不报价，编码 `[待确认]`。
6. 不发布供应商的 ISO/CE/专利/“X 天发货”/“终身维护”/保修；SM 目录里的 CE/RoHS 也要有证书才写。
7. 冲突参数在文案里写 “[to be confirmed]”，在落地页 spec 表用 “To be confirmed” 证据标签；“Open points” 段**默认关闭**（`show_open_points: false`；copy PDF 默认跳过 OPEN POINTS 段），只在内部审阅版打开。
8. 低分辨率 SM 目录图：LANCZOS 放大 2-4× + 轻锐化，另存 `-4x`，make_product 的 UPSCALED 优先用；海报放大 > 2.5× 会警告。
9. 带中文字、二维码、水印、人手的片段：裁切（记录 crop）或弃用；**只把 SM-500 自己的片段配在 SM-500 句子上**，其他机型片段只配定制款句子，并在 YouTube 描述里说明。
10. edge-tts 某句 NoAudio：自动重试 5 次（v2 已内置），仍失败就改写那一句（更短、数字写成单词）。
11. PPT 转 PDF（LibreOffice）页脚会折行/字体替换：页脚保持短，渲染后逐页看；copy PDF 页脚已缩短。
12. 模板固定 After-sales 页 “1 day lead-time (spare parts)” 保留（Jason 2026-11-20），是允许的例外；产品文案本身不写交期。
13. 讲者备注随 PPTX 发出：备注里也不写 never-publish 词（连 “no lead time stated” 这种否定句也会命中）。
14. scrub 误报：base64 视频里的随机字母（1688、RMB…）→ v2 去掉所有 `data:<mime>;base64`；西语 “accionadas” 命中 1688 平台词 “Accio” → v2 对字母开头/结尾的词做字母边界匹配。
15. 落地页最后嵌入视频：视频定稿 → 再 `build_all.sh`；重渲染视频必须重建落地页（否则页内是旧片）。嵌入用 720/480 px CRF 28，页面约 5 MB。
16. YouTube 章节每段 ≥ 10 s（短场景合并）；宣传片 CRF 25 控制体积。
17. 阿语/俄语自译 → 交付时提醒母语复核；ar 必须 rtl。
18. kit.yaml 的 slug = 文件前缀（料架 kit 曾出现 slug 与文件名不一致）。
19. 海报文字只取文案原句（make_posters.py 强制），海报不出价格。
20. 并行时每条线只写自己的 out 子目录；facts/models/copy 改动只在 Phase 1 或经 Jason 确认后统一改，然后所有受影响输出重建。

## 9. 升级与维护
- **版本（SemVer）**：major = 流程或输入/输出契约变化；minor = 新输出/参数/脚本；patch = 修正、措辞、never_publish 新词、新 example。`VERSION`、SKILL.md front matter（version + metadata.version/updated）、`CHANGELOG.md` 同步：`python3 scripts/bump_version.py patch|minor|major "说明" --kit <产品>`。在仓库克隆里改；commit/push 由 Jason 做或经他明确同意。
- **每做完一个产品**：① kit 的 never_publish 合并进 `config/never_publish.txt`（patch）；② `python3 scripts/export_example.py <kit> examples/<product> [--keep-model] [--poster <png>]`（通过公开检查才提交）；③ Jason 的通用反馈写进第 8 节；④ 新脚本/参数（minor）或流程变化（major）。
- **Jason 怎么给反馈**：直接说（中文即可），例如“海报不要放第三张图”“以后编码用 X”。记录到 kit `STATUS.md` 反馈记录（原话 + 日期）；对以后所有产品都成立的，写进第 8 节并 bump。
- **已知问题**：维护在 CHANGELOG 最新条目；当前见 CHANGELOG 2.0.0。
- **依赖变化**：smt-product-landing-page 的 `build_page.py` 改了插入点（`os.makedirs(OUTDIR` / `<section id="fit"` / `"disclosure"` / `"videos"`）时 build_page_ext.py 会断言失败 → 更新本 skill（minor）；ppt-rebrand 上游加入 allow_brands 后 patch_pptr.sh 自动不改。

## 10. 脚本一览
| 位置 | 作用 |
|---|---|
| `scripts/new_kit.py` | 建 kit：模板、tools、landing-src、quote、kit.yaml、facts/models/STATUS 骨架、logo、kit 内 never_publish |
| `scripts/scrub_check.py` | 检查门：never_publish 词（skill+kit），去 data: URI、字母边界、PDF 文本、`--visible-text`、`--allow` 例外 |
| `scripts/make_posters.py` | 海报 PNG（social/story/A4）+ A4 PDF + texts.json；文字/价格/禁词/溢出闸门；`--draft` |
| `scripts/patch_pptr.sh` | 复制 ppt-rebrand 到 `/workspace/work/pptr` 并让 validate_spec 认 `meta.allow_brands` |
| `scripts/export_example.py` | 把 kit 的公开部分导出到 `examples/<product>/` 并做公开检查 |
| `scripts/price_usd.py` | CNY → USD 规则（命令行） |
| `scripts/bump_version.py` | 升版本 + CHANGELOG |
| kit `tools/kitcfg.py` | 读 kit.yaml（slug、路径、仓库位置） |
| kit `tools/render_copy_pdf.py` | 文案 TXT → 品牌 PDF（默认跳过 OPEN POINTS / INTERNAL 段） |
| kit `tools/make_video_www.py` | 视频引擎（smt-brand-kit 版 + 片尾 www + TTS 重试） |
| kit `tools/make_posters.py` | 同 scripts/make_posters.py（kit 内副本） |
| kit `landing-src/build_all.sh` | 落地页一条命令：strings → 翻译 → product.json → 构建 → check → 嵌视频 → check → zip |
| kit `landing-src/build_page_ext.py` | 通用扩展：产品块、FAB、对比、选型（无价）、定制款、应用、自有视频、关闭 Open points、nav；`page_hooks.py` 放产品专属段/计算器 |
| kit `landing-src/embed_videos.py` | 宣传片 + Shorts 内嵌为 base64（单文件） |
| kit `landing-src/tr2json.py` / `merge_tr.py` / `shot.py` | 翻译 → i18n（键对齐）/ 复用旧 kit 翻译 / 截图 QA |
| kit `quote/make_quote.py` | 报价 XLSX + PDF（kit.yaml quote.*；拒绝未定价） |

## 11. 目录结构
```
taobao-to-sm-marketing/
  SKILL.md  README.md  VERSION  CHANGELOG.md
  config/   config.example.yaml   never_publish.txt
  scripts/  new_kit.py  scrub_check.py  make_posters.py  patch_pptr.sh  export_example.py  price_usd.py  bump_version.py
  templates/kit/  STATUS.md  COPY-TEMPLATE.md  posters.example.json  spec.example.json  video-*.example.json
                  config/{never_publish.txt,scrub_allow.txt}  tools/*  landing-src/*  quote/make_quote.py
  examples/  README.md  squeegee/  wiping-paper/  ai-splicing-tape/  pcb-magazine-rack/  jumper-forming-machine/
```
