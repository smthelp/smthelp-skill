# smt-viral-short-video-remake

爆款短视频复刻 v1.3（豆包 / Seedance 版）→ Southern Machinery SMT/THT 外贸营销定制版 v2.0.0。

## 相比原版的改动
- 行业锁定 SMT/THT 设备外贸；新增产品线、买家痛点、区域要点、钩子库（references/smt-industry-context.md）。
- 新增硬规则：规格与实测成对（S3000 20,000 / 约 10,000 CPH）、设备镜头优先实机素材、AI 机器画面标"AI 示意"、品牌与 CTA、去竞品/供应商标识、发布须 Jason 审核。
- 出片从"固定 Seedance 2.5"改为三条路径：A 仅提示词（Seedance/即梦）、B 实机素材 ffmpeg 剪辑、C 混合。
- 拆解工具改为 Hark 可用：analyze_video、web_fetch、ffmpeg 抽帧；视频号/抖音素材经 wechat-channels-* 下载技能获取。
- 剧本中英对照，适配 Shorts/TikTok/Reels/LinkedIn/视频号/抖音；新增发布文案草稿与四方质检。

## 文件
- SKILL.md — 技能主体
- references/smt-industry-context.md — 行业与产品语境
- references/output-template.md — 交付模板
- agents/openai.yaml — 跨平台清单
- VERSION

## 相关技能
smt-product-video-rebrand · b2b-short-video · smt-short-video-copy · wechat-channels-wx-download · wechat-channels-res-downloader
