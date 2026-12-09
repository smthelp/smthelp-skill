# STATUS - {NAME} kit

| 项目 | 内容 |
|---|---|
| 产品（英文） | {NAME} |
| SEO slug（文件名前缀） | {SLUG} |
| 主题 / 角度（Jason 原话） | |
| 编码 | 前缀 {PREFIX}；规则：[待 Jason 确认]；SM 自有目录编码优先 |
| 来源 | sources/：淘宝/天猫/1688 PDF × ? 家（tag A-?，见 facts.md）+ MP4 × ? + SM 自有资料 |
| 要的输出 | 文案 TXT+PDF / PPT / 单文件落地页 / 视频 / 海报 / 报价 |
| 价格依据 | 店铺：[待确认] · 规则：lowest_variant / per_sku · 读取：PDF / 实时页面 · 公式 USD = round(CNY×2÷6.6) |
| 阶段 | 建 kit |
| 最后更新 | {DATE} |

### 检查门
- [ ] scrub_check.py OK（默认 + --visible-text）
- [ ] 价格只在 out/quote/（以及内部 facts.md / models.py）
- [ ] 无交期 / 质保 / 现货 / 认证 / 节省百分比；SM 数字注明 "SM catalogue figure"
- [ ] not-affiliated 句（每个出现的第三方品牌）
- [ ] PPT run.py PASS（17 页）+ PDF 渲染目检
- [ ] 视频 ffprobe：Promo 60-95 s 1920x1080、Shorts 20-26 s 1080x1920，均有 AAC；抽帧目检
- [ ] 落地页 check_page OK（嵌入视频前后各一次）、shot.py en/ar 截图目检、ar = rtl、无横向滚动
- [ ] 海报 make_posters.py OK + 每张 PNG 目检
- [ ] 报价 XLSX + PDF（只含已定价行）

### 输出
-

### 待 Jason 确认
1. 编码规则 / 建议码
2. 价格依据（店铺 + 规则）
3. 冲突参数（to be confirmed）
4. 认证、兼容机型写法
5. 不能清洗干净的图片 / 视频片段
6. 阿语 / 俄语母语复核

### 反馈记录（Jason 原话 + 日期；通用的规则回写 skill）
-
