# smthelp-trilingual-tech-whitepaper

Southern Machinery 三语（中文 / English / 日本語）技术白皮书 / 设计指引生成 skill。

**面向团队的一句话**：把客户附件 + IPC 标准 + 本地 skill 事实，做成有来源标签、有待确认标记、有风险登记的三语工程文档；输出 Markdown 与 A4 打印就绪的品牌 HTML。

## 快速开始

```bash
# 1. 抽取附件文本
python3 scripts/extract_attachments.py --src /path/to/customer/files --out /path/to/out/_extract

# 2. Agent 按 SKILL.md §5.2 流程写作三语 Markdown（模板在 templates/）

# 3. 一致性校验
python3 scripts/verify_consistency.py --dir /path/to/out --prefix Design_Guideline

# 4. 渲染 HTML（单语 + 合订）
python3 scripts/render_html.py --dir /path/to/out --prefix Design_Guideline --lang all --combined

# 5. 一键编排（3+4 + changelog）
python3 scripts/build_whitepaper.py --out /path/to/out --prefix Design_Guideline --html --combined --verify

# 6. 包结构自检（维护者）
python3 scripts/selfcheck.py
```

依赖：`markdown` 3.x（`pip install markdown`）。其余脚本使用标准库。

## 目录结构

```
smthelp-trilingual-tech-whitepaper/
├── SKILL.md                # 触发条件、硬规则、输入输出、版本管理、升级流程
├── VERSION                 # 流程版本号
├── CHANGELOG.md            # 变更记录（双层版本说明）
├── README.md               # 本文件
├── config/
│   ├── defaults.json       # 品牌色、打印、输出开关、禁用词
│   ├── languages.json      # 语种、html lang、待确认标记
│   ├── source-tags.json    # [A]/[S]/[I]/[F]/[R] 溯源规则
│   └── ipc-profiles.json   # IPC 条款/公式配置
├── templates/
│   ├── guideline-outline.md
│   ├── parameter-table.md
│   ├── footer-snippet.md
│   └── html-print.css
├── scripts/
│   ├── extract_attachments.py
│   ├── render_html.py
│   ├── verify_consistency.py
│   ├── selfcheck.py
│   └── build_whitepaper.py
├── references/
│   ├── source-hierarchy.md
│   ├── extraction-playbook.md
│   ├── html-print-spec.md
│   └── adversarial-review.md
└── examples/
    └── sjf1001-jumper-wire-pip/README.md
```

## 与既有 skill 的分工

- 本 skill：**工程型**设计指引 / 技术白皮书，三语，带溯源与风险登记。
- `smt-tht-industry-whitepaper`：**营销型**行业白皮书大纲（Lead Magnet），英文。
- 两者并存，不合并、不改名。

## 版本管理

| 层 | 文件 | 何时 bump |
|---|---|---|
| 流程版本 | `VERSION` + `SKILL.md metadata.version` | 流程/规则/脚本接口变更 |
| 配置版本 | `config/*.json config_version` | 语种、品牌色、溯源标签、IPC 画像变更 |
| 文档版本 | 输出文件名 `_v{X.Y.Z}` | 项目内容增改 |

原则：改配置不改 `SKILL.md` 逻辑。每次 bump 都写 `CHANGELOG.md`。

## 升级流程（维护者）

1. `git -C F:/smthelp-skill-repo fetch origin main`（后台执行），再 rebase。
2. 非破坏性增量修改；不重命名、不合并 skill。
3. `python3 scripts/selfcheck.py`。
4. `python3 scripts/verify_consistency.py --examples`。
5. 更新 `CHANGELOG.md` 与 `VERSION`。
6. 提交：`smthelp-trilingual-tech-whitepaper vX.Y.Z: <说明>`。
7. 用一次性 token URL 推送；修正本地 `origin/main` tracking ref。
8. 若要在当前 WorkBuddy 会话调用，确保 `~/.workbuddy/skills/` 的 junction 指向本目录并重启 WorkBuddy。

## 已知边界

- 本版本**不直接生成 PDF**。输出品牌化 HTML，用户在浏览器 `Ctrl+P` → 另存为 PDF。
- 云端文档若被指定为权威源，后续改动走 library doc 编辑路径；本地文件降级为留档。
