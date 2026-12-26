<div align="center">

# Industry Research Deep Dive

**决策导向的行业调研 Skill：从"行业是什么样"到"我该不该进、怎么进、何时止损"**

[![CI](https://github.com/ccjjqq1211/industry-research-deep-dive/actions/workflows/ci.yml/badge.svg)](https://github.com/ccjjqq1211/industry-research-deep-dive/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-6B46C1?logo=anthropic)](https://agentskills.io/specification)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

**给需要"判决"而不是"资料汇编"的人：创业者、战略、分析师。**

一个 SKILL.md · 10 册方法参考 · 17 个出图与排版函数 · 中文零乱码

[30 秒看产出](#-30-秒看真实产出) · [它如何改变结论](#-它如何改变一个结论) · [快速上手](#-快速上手) · [安装到 Agent](#-安装到你的-agent) · [English](README.md)

<img src="docs/social-preview.zh.png" alt="Industry Research Deep Dive" width="100%">

</div>

---

## 30 秒看真实产出

不想读文档？直接看它跑出来的是什么。下面这份 7 页 Word 报告，由一条命令从公开数据生成：**8 张图表 + 分章正文 + 数据表 + 来源标注，全部自动排版**。

```bash
git clone https://github.com/ccjjqq1211/industry-research-deep-dive.git
cd industry-research-deep-dive
pip install -r scripts/requirements.txt

python examples/end_to_end_demo.py
# → 生成 8 张图表 + examples/示例报告_新能源汽车.docx（7 页，闸门 0 问题）
```

<p align="center">
  <img src="docs/report-demo.gif" alt="示例报告翻页预览" width="400">
  <br>
  <sub>示例报告共 7 页：8 张图表 + 分章正文 + 数据表 + 来源标注，全部自动排版</sub>
</p>

| 市场总量与增速 | 产业链利润分布 | 赛道定位 |
| :---: | :---: | :---: |
| ![](examples/fig1_market_size.png) | ![](examples/fig4_value_chain.png) | ![](examples/fig8_bcg.png) |

> 示例数据来自中国汽车工业协会公开口径，仅用于演示产出形态；正式报告须替换为你自己核实的数据。

---

## 它如何改变一个结论

同样问"要不要进入某个行业"，普通输出与本 Skill 的输出差别在这里：

| 维度 | 常见输出 | 本 Skill 要求 |
|---|---|---|
| **判决** | "机遇与挑战并存，建议谨慎乐观" | `CONDITIONAL GO`，并写明解除条件与截止日期 |
| **数据** | "市场规模约数千亿" | 机构 + 文件 + 时间 + 定位，缺一项标 `[待核]` |
| **路径** | 分析完行业就结束 | 候选路径六维打分，给出推荐项与淘汰项及理由 |
| **止损** | 无 | Kill Criteria 相对 baseline 设定，含成本上限与触发动作 |
| **证据等级** | 不区分 | L1–L4 分级；无付费验证不得给 GO |

一个真实例子：评估"二手医疗设备翻新"时，AI 很容易给出"市场空间大、政策支持、建议进入"。

但按本 Skill 的闸门走一遍，结论会变成：

> **CONDITIONAL GO（信心 35%）**：方向成立，但当前证据仅 L2（见过人咨询、未见付费）。三个硬前置——①确认翻新资质与注册证路径；②拿到 ≥3 家医院的真实采购意向；③锁定一台可翻新样机与工程师资源。前置未达成前不投入产线。

差别不在文采，在于**它逼你把"看起来不错"拆成"什么条件下才成立、不成立时怎么退"**。

---

## 为什么需要它

让 AI 做行业调研，最常见的三种翻车：

| 翻车现场 | 表现 |
|---|---|
| **正确的废话** | PESTEL、SWOT、五力样样齐全，读完仍不知道该不该做 |
| **凭印象编数** | "市场规模约数千亿"——没有机构、没有年份、没有口径 |
| **只给分析不给判决** | 结论停在"机遇与挑战并存"，没有路径、没有止损线 |

> **能力边界（请先读）**：本仓库是**方法论 + 报告骨架 + 图表/排版工具库**，不是一键出稿的调研机器人。它不内置联网检索、不自动取数；市场规模、份额、政策等事实须由使用方（或宿主 Agent 的检索工具）先核实后填入。脚本负责框架、出图与 Word 排版。

## 核心能力

- **三档输出，按需投入**：概览扫描版（快速摸底）→ 深度决策版（TAM/SAM/SOM、路径六维打分、单位经济、12 周路线图）→ 紧凑可行性版（直给做什么/不做什么）。
- **证据闸门**：GO 必须有付费验证（L3+）；数据仅是"待提供/假设"时最高只能 CONDITIONAL GO。
- **反幻觉纪律**：信源三层过滤（P0 官方 / P1 媒体 / P2 口述）、`[待核]` 标记、引用四要素（机构+文件+时间+定位）、软文指纹识别。
- **可直接复算的财务**：单位经济、三情景敏感性、Kill Criteria 相对 baseline 设定。
- **8 类图表 + Word 排版**：勃艮第红学术配色，中文自动回退字体，Linux/macOS/Windows 均不出方块。
- **机器质量闸门**：`validate_docx` 在交付前拦截表头空值、列数不齐、图片超宽、标题越界等问题，全部中文报错。

## 八类图表

<table>
<tr>
<td width="25%" align="center"><b>市场规模与增速</b><br><img src="scripts/skill_examples/example_1_market_size.png" alt="市场规模"></td>
<td width="25%" align="center"><b>份额结构</b><br><img src="scripts/skill_examples/example_2_market_share.png" alt="份额"></td>
<td width="25%" align="center"><b>五力雷达</b><br><img src="scripts/skill_examples/example_3_five_forces.png" alt="五力"></td>
<td width="25%" align="center"><b>产业链利润池</b><br><img src="scripts/skill_examples/example_4_value_chain.png" alt="产业链"></td>
</tr>
<tr>
<td width="25%" align="center"><b>堆叠趋势</b><br><img src="scripts/skill_examples/example_5_stacked_trend.png" alt="堆叠"></td>
<td width="25%" align="center"><b>价格多序列</b><br><img src="scripts/skill_examples/example_6_price_trend.png" alt="价格"></td>
<td width="25%" align="center"><b>成本半对数</b><br><img src="scripts/skill_examples/example_7_cost_decline.png" alt="成本"></td>
<td width="25%" align="center"><b>BCG 定位</b><br><img src="scripts/skill_examples/example_8_bcg.png" alt="BCG"></td>
</tr>
</table>

## 快速上手

```bash
git clone https://github.com/ccjjqq1211/industry-research-deep-dive.git
cd industry-research-deep-dive
pip install -r scripts/requirements.txt

# 方式一：跑端到端示例，看完整产出（推荐第一次）
python examples/end_to_end_demo.py

# 方式二：只重新生成 8 张示例图，核对字体与出图
python scripts/generate_report_template.py
```

**在自己的脚本里调用**：

```python
import sys
sys.path.insert(0, "scripts")
import generate_report_template as R

# 1) 市场规模图（growth 传百分数数值：20% 写 20.0；缺失点用 None）
R.chart_market_size(
    years=["2023", "2024", "2025E"],
    values=[120.5, 186.0, 268.4],
    growth=[None, 54.4, 44.3],
    title="XX 行业市场规模与增速（亿元）",
    save_path="fig1.png", unit="亿元",
)

# 2) 组装 Word 报告
from docx import Document
doc = Document()
R.add_heading(doc, "一、行业概况", level=1)
R.add_para(doc, "结论先行：……")
R.add_chart(doc, "fig1.png", "图1 市场规模与增速", "来源：XX 协会 2025")
R.add_table(doc, ["指标", "数值"], [["市场规模", "268 亿元"]], widths=[6, 4])

# 3) 交付前跑质量闸门
issues = R.validate_docx(doc)
doc.save("report.docx")
```

## 安装到你的 Agent

本仓库遵循 [Agent Skills 开放规范](https://agentskills.io/specification)，目录名与 `name` 字段一致，可直接被支持该规范的 Agent 加载。

**最快：用 [skills](https://skills.sh) 命令行工具一条命令安装**（支持 Claude Code、Codex、Cursor、Copilot、Gemini CLI 等）

```bash
# 装到当前项目
npx skills add ccjjqq1211/industry-research-deep-dive

# 或装到用户级，所有项目可用
npx skills add ccjjqq1211/industry-research-deep-dive -g
```

**Claude Code / 通用 Agent Skills 客户端（手动安装）**

```bash
# 一条命令，装到用户级（所有项目可用）
git clone https://github.com/ccjjqq1211/industry-research-deep-dive.git ~/.claude/skills/industry-research-deep-dive

# 或先克隆到任意位置，再按项目复制
git clone https://github.com/ccjjqq1211/industry-research-deep-dive.git
cp -r industry-research-deep-dive .claude/skills/
```

**Codex / Cursor**

```bash
cp -r industry-research-deep-dive .agents/skills/    # Codex
cp -r industry-research-deep-dive .cursor/skills/    # Cursor
```

安装后，直接描述任务即可触发，例如：

> 用 industry-research-deep-dive 做一次"二手医疗设备翻新"赛道的进入可行性判断，输出紧凑版。

> 帮我评估要不要进入预制菜 B 端供应链，按深度决策版出报告，图表用勃艮第红。

## API 速览

### 图表函数（输出 PNG）

| 函数 | 用途 | 关键约束 |
|---|---|---|
| `chart_market_size` | 规模柱 + 增速折线双轴 | `growth` 传百分数数值；缺失用 `None` |
| `chart_market_share` | 份额环形图 | 合计偏离 100% 会告警 |
| `chart_five_forces` | 五力雷达 | 评分须在 1–5 |
| `chart_value_chain` | 产业链 / 利润池水平条 | 未知毛利率填 `None` |
| `chart_stacked_trend` | 堆叠柱 | 绝对量需显式指定 `ylabel` |
| `chart_price_trend` | 多序列折线 | 系列数超 4 自动循环配色 |
| `chart_cost_decline` | 成本半对数曲线 | `cost` 必须全为正 |
| `chart_bcg_matrix` | BCG 四象限气泡 | `x∈[0,1]`、`y∈[0,100]`、`label` 必填 |

### Word 排版与校验

| 函数 | 用途 |
|---|---|
| `add_heading` | 分级标题（level 1/2/3，勃艮第红 16pt） |
| `add_para` | 正文段落，首行缩进按字符单位（非固定厘米） |
| `add_bullet` | 项目符号条目 |
| `add_table` | 表头底纹白字、跨页重复表头、行不拆分 |
| `add_chart` | 居中插图 + 图题 + 自动补"数据来源：" |
| `add_source` | 单独来源小字行 |
| `set_cell_bg` | 单元格底色 |
| `configure_palette` | 一键切换主配色（品牌化场景） |
| `validate_docx` | 成稿质量闸门，返回 issues 列表 |

## 目录结构

```
industry-research-deep-dive/
├── SKILL.md                      # 主方法论（约 350 行）：三档路由、决策闸门、反幻觉规则；详细武器与自检清单按需加载
├── README.md                     # 本文件
├── CONTRIBUTING.md               # 贡献指南
├── LICENSE                       # MIT
├── examples/                     # 端到端可运行示例
│   ├── end_to_end_demo.py        # 数据 → 8 图 → 7 页 Word 报告，一条命令跑通
│   ├── make_social_preview.py    # 生成中英文社交预览图
│   ├── fig1–fig8 *.png           # 示例产出图表
│   └── 示例报告_新能源汽车.docx   # 示例产出报告（可直接打开查看效果）
├── docs/
│   ├── social-preview.png        # 英文社交分享预览图（1280×640）
│   ├── social-preview.zh.png     # 中文社交分享预览图（1280×640）
│   ├── report-demo.gif           # 示例报告翻页动图（232KB）
│   ├── TOPICS.md                 # 仓库简介与 topics 设置建议
│   ├── promotion-checklist.md    # 发布与分发操作清单
│   └── launch-post.md            # 发布文（可直接用于社区投稿）
├── .github/
│   ├── ISSUE_TEMPLATE/           # Bug / 功能提议模板
│   └── pull_request_template.md  # PR 模板（含回归清单）
├── references/                   # 方法参考册，按需分层加载以控制 token
│   ├── framework.md              # PESTEL / 五力 / SWOT / BCG / Fermi 估算及适用边界
│   ├── report-outline.md         # 三档报告骨架与附录规范
│   ├── financial-model.md        # 单位经济 / 三表 / 估值口径
│   ├── indicators.md             # 分行业指标预警线库
│   ├── data-sources.md           # 信源三层过滤与六轮检索路径
│   ├── extended-weapons.md       # 扩展武器：融资条款、组织、风险工程等
│   ├── script-api.md             # 脚本函数签名速查
│   └── examples.md               # 数据形状约定与示例
└── scripts/
    ├── generate_report_template.py  # 17 个公开函数，全部带中文入参校验
    ├── requirements.txt
    └── skill_examples/            # 8 张示例图
```

## 决策闸门速查

装不装都可以先用这张表自查。任何一份行业判断，过不了这五关就别当结论用：

| # | 闸门 | 不合格的表现 | 合格标准 |
|---|---|---|---|
| 1 | **证据等级** | 用"行业普遍认为""大家都说"支撑结论 | 明确写出 L1–L4 等级；无付费验证不得给 GO |
| 2 | **数字可追溯** | "市场规模约千亿" | 机构 + 文件 + 时间 + 定位，四要素齐全，否则标 `[待核]` |
| 3 | **路径可比较** | 只分析行业，不给候选路径 | ≥2 条候选路径同口径打分，给出淘汰项及理由 |
| 4 | **经济可复算** | 只说"毛利很高" | 单位经济拆到人/单，三情景列在同一张假设表 |
| 5 | **止损可执行** | 无止损线，或拍脑袋绝对值 | Kill Criteria 相对 baseline，含成本上限与触发动作 |

**一条硬规则**：单个板块 `[待核]` 占比超过 30%，说明检索深度不够，退回重搜，不能带病交付。

## 适用场景

- 创业方向 / 业务线可行性：值不值得做、能不能进
- 赛道筛选与进入路径：多条候选路径打分排序、淘汰项说明
- 产业链、竞品与供需格局摸底
- 单位经济测算、12 周路线图与止损线设定
- 需要落到"做什么、不做什么、何时收手"的决策型报告

行业无关：半导体、AI、新能源、医药、消费、文旅、高端制造、服务业均可套用。

## 设计取舍

- **为什么主文件有 1000+ 行？** 方法论按"总则 → 分档流程 → 决策武器 → 自检清单"组织，并用分层加载把 56 个弱相关武器块移入 `extended-weapons.md`，主文件只保留主线，避免 token 浪费。
- **为什么不内置检索？** 检索结果高度依赖工具与时效，把取数交给宿主 Agent、把判断纪律留给 Skill，职责更清晰，也更不容易产生"看似有来源"的幻觉。
- **为什么强调 `[待核]`？** 单个板块 `[待核]` 占比超过 30% 就退回重搜——宁可承认缺数据，不用模糊词伪装成已核实。

## Contributing

Issue 与 PR 均欢迎，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。特别欢迎：补充行业指标库、新增图表类型、框架适用边界案例、真实使用示例。

## English

**Industry Research Deep Dive** is a decision-oriented industry research skill following the [Agent Skills open specification](https://agentskills.io/specification).

Most AI-generated industry reports fail in the same three ways: they are informative but inconclusive, they invent numbers without a source, and they stop at "opportunities and challenges coexist" without a verdict. This skill forces a different output: a **GO / CONDITIONAL GO / NO-GO** verdict with evidence levels (L1–L4), traceable citations (institution + document + date + locator), scored candidate paths, recomputable unit economics, and kill criteria set against a baseline rather than guesswork.

It ships a `SKILL.md` methodology (three tiers: scan / deep-dive / compact feasibility), 8 reference manuals, and 17 Python helpers covering 8 chart types plus Word assembly with Chinese-native validation. Note: it does **not** browse the web or fetch data itself — facts must be verified by the caller and filled in.

```bash
pip install -r scripts/requirements.txt
python examples/end_to_end_demo.py          # data → 8 charts → 7-page Word report
python scripts/generate_report_template.py  # regenerate 8 sample charts
```

## License

[MIT](LICENSE) © 2026 ccjjqq1211

## Disclaimer

本仓库提供方法论与工具，输出的判断与数字不构成投资、经营或法律建议；请结合实时核实的数据与合规要求使用。

---

<div align="center">

如果这个 Skill 对你的行业判断有帮助，欢迎 **Star** ⭐ 让更多人看到

</div>
