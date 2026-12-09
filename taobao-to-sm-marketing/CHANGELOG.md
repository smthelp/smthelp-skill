# Changelog - taobao-to-sm-marketing
Semantic versions: major = workflow or I/O change, minor = new output / parameter / script, patch = fixes, wording, never-publish terms.
Add entries with `python3 scripts/bump_version.py <part> "note" --kit <product>`.

<!-- new entries -->
## 2.0.0 - 2026-12-09
从 3 个真实 kit 学习后的大版本：AI 径向接料带（淘宝 8 家，2026-11-20）、SMT PCB 防静电料架（淘宝 13 家，11-21）、SM-500/SM-506 跳线成型机（1688 9 家 + SM 目录，12-09）。
- 流程/契约（major）：SKILL.md 全部重写（中文）：触发条件与不适用、输入规范（SM 自有资料优先、编码由 Jason 定、价格依据 = 店铺 + 规则 + 读取方式，1688 实时 SKU 价、定制款不报价）、输出规范表（文件名 + 验收标准）、Phase 0-4 与并行编排（核心先行 → PPT/视频/海报/落地页并行 → 落地页最后嵌入定稿视频）、质量门、硬规则、20 条已学规则、升级维护。
- 新输出：海报图片 `scripts/make_posters.py`（1080×1350 社媒、1080×1920 竖版、A4 300 dpi PNG + PDF、texts.json；文字必须来自文案 TXT，价格/禁词/溢出闸门，自动缩减内容层级，低清图放大警告）。
- 新输出规范：文案 TXT + 品牌 PDF（`tools/render_copy_pdf.py`，默认跳过 OPEN POINTS 段）；落地页 = 单个 HTML，宣传片 + Shorts 以 base64 内嵌（`embed_videos.py`）。
- 新 kit 脚手架（`new_kit.py`）：kit.yaml v2（theme、platform、sm_catalogue、price_read、outputs.posters、quote.*、paths）、`tools/kitcfg.py`、`tools/make_video_www.py`（片尾 www、edge-tts 5 次退避重试并指出失败句）、`tools/make_posters.py`、STATUS.md / COPY-TEMPLATE.md / posters.example.json、kit 内 never_publish + scrub_allow、SM logo。
- 落地页模板通用化：`build_all.sh` 从 kit.yaml 取 slug/zip；`build_page_ext.py` 数据驱动（产品块、FAB、对比、选型表取 models.py 编码且无价格、定制款、应用、自有视频、nav）、“Open points” 默认移除（show_open_points）、`page_hooks.py` 放产品专属段与计算器（附跳线机示例）；`tr2json.py` 自动补语言中性键 + neutral_keys.txt；`merge_tr.py` 通用；`shot.py` 截图 QA。示例内容带 EXAMPLE_FROM 保护，未改写前拒绝运行。已用新模板重建跳线机落地页：check_page OK（嵌入前后）、7 语言、单文件 4.8 MB。
- 报价模板通用化：kit.yaml quote.title/unit/qno/images/notes；用 name_en；去掉 `[待确认]`；custom 行不报价。
- `scrub_check.py`：去除任意 MIME 的 data: URI（修 base64 视频误报）、字母边界匹配（修 “Accio”/“accionadas”）、自动合并 kit 的 never_publish、扫描 PDF 文本、`--visible-text`、`--allow` 例外文件、`--paths`。
- `scripts/patch_pptr.sh`：复制 ppt-rebrand 到 /workspace/work/pptr 并让 validate_spec 认 `meta.allow_brands`（仓库 v1.1.0 不认）；已验证跳线机 spec PASS（17 页）。
- `scripts/export_example.py`：导出公开 example（kit.yaml 去价格依据、models_public.py 无 CNY/供应商原文、海报小图）并做公开检查。
- examples：新增 ai-splicing-tape / pcb-magazine-rack / jumper-forming-machine（含 STATUS.example.md、海报预览）；squeegee 与 wiping-paper 改为公开版（删除 facts.md / make_quote.py，models.py → models_public.py，去掉 CNY 与商品 id）。
- `config/never_publish.txt`：合并 3 个 kit 的店铺名/品牌/型号/电话/商品 id（+126 词）；config.example.yaml 去掉店铺名与 Drive id。
- `bump_version.py`：同时更新 front matter 顶层 version。
- 已知问题：沙箱无 LibreOffice 时 PPT→PDF 需 Drive 或本地渲染；ar/ru 为自译需母语复核；落地页翻译仍需逐键写 tr/<lang>.txt；海报只支持英文（Montserrat 无中文字形）；AI 胶带 kit 的 PPT 备注含 “lead time” 否定句（scrub 命中，按规则 13 改备注或加 allow）。

## 1.0.0 - 2026-11-20
- First release, distilled from three Taobao -> SM kits built 2026-11-19: stencil storage rack (S-Series), printer squeegees (all brands), stencil wiping paper rolls.
- Outputs: facts.md, models.py SKU list, 17-slide PPT (smt-product-ppt-rebrand), 7-language landing page + zip (smt-product-landing-page), promo + Shorts + SRT + YouTube SEO txt (smt-brand-kit make_video.py), separate USD price list XLSX + PDF.
- Scripts: new_kit.py, scrub_check.py, price_usd.py, bump_version.py; templates/kit with quote and landing-src builders.
- Known issues: edge-tts sometimes returns NoAudio for one line (re-run or reword); no LibreOffice in the sandbox, so PPT preview needs Drive render or local check; ppt validator needs meta.allow_brands for brands such as Panasonic.
