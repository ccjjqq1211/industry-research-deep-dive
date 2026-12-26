# Industry Research Deep Dive

**决策导向的行业调研方法论 + 报告骨架 + 图表 / Word 排版工具库**

[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](#-license)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](#-contributing)

> 做行业调研最容易掉进三个坑：写成一堆正确的废话、凭印象编数字、堆砌 PESTEL / SWOT 却不给结论。本项目把调研拉回到一个决策问题——**能不能进、走哪条路径、投多少、什么条件下止损**，并配套可直接调用的出图与报告排版函数。

> **能力边界**：本仓库是方法论与工具库，不内置联网检索、不自动取数、不一键生成终稿；市场规模、份额、政策等事实须由使用方先检索核实后填入。

## ✨ 核心特性

- **决策导向三档输出**：概览扫描版（快速摸底）、深度决策版（市场口径、路径打分、单位经济、路线图与止损信号）、紧凑可行性版（小团队进入决策，直给做什么 / 不做什么）。
- **8 类内置图表**：规模双轴、份额环形、五力雷达、产业链利润池、堆叠趋势、价格多序列、成本半对数、BCG 气泡。
- **Word 报告骨架与排版**：分级标题、表头跨页重复、行不拆分、图题与来源行、成稿质量闸门。
- **反幻觉纪律**：信源三层过滤、`[待核]` 标记、引用四要素、软文指纹，避免用模糊词包装未核实数据。
- **输入即校验**：长度不等、空序列、NaN、五力越界、成本非正、BCG 越界、表格列数不齐、图片超宽等均给出中文提示或拦截。
- **配色可配置**，中文字体自动回退；行业无关，半导体 / AI / 新能源 / 医药 / 消费 / 文旅 / 制造 / 服务均可套用。

## 📊 示例图表

| 市场规模与增速 | 份额结构 | 五力雷达 | 产业链利润池 |
| :---: | :---: | :---: | :---: |
| ![](scripts/skill_examples/example_1_market_size.png) | ![](scripts/skill_examples/example_2_market_share.png) | ![](scripts/skill_examples/example_3_five_forces.png) | ![](scripts/skill_examples/example_4_value_chain.png) |

| 堆叠趋势 | 价格走势 | 成本下降曲线 | BCG 定位 |
| :---: | :---: | :---: | :---: |
| ![](scripts/skill_examples/example_5_stacked_trend.png) | ![](scripts/skill_examples/example_6_price_trend.png) | ![](scripts/skill_examples/example_7_cost_decline.png) | ![](scripts/skill_examples/example_8_bcg.png) |

## 🎯 适用场景

- 创业方向 / 业务线可行性判断：值不值得做、能不能进；
- 赛道筛选与进入路径选择：多条候选路径打分排序；
- 产业链、竞品与供需格局摸底；
- 单位经济测算、12 周路线图与止损线（Kill Criteria）设定；
- 结论必须落到"做什么、不做什么、何时收手"的决策型报告。

## 🚀 快速上手

```bash
pip install -r scripts/requirements.txt
```

```python
import sys
sys.path.insert(0, "scripts")
import generate_report_template as R

# 1) 出一张市场规模图（growth 传百分数数值：20% 写 20.0）
R.chart_market_size(
    years=["2023", "2024", "2025E"],
    values=[120.5, 186.0, 268.4],
    growth=[None, 54.4, 44.3],
    title="XX 行业市场规模与增速（亿元）",
    save_path="fig1.png", unit="亿元",
)

# 2) 拼一页 Word
from docx import Document
doc = Document()
R.add_heading(doc, "一、行业概况", level=1)
R.add_para(doc, "结论先行：……")
R.add_chart(doc, "fig1.png", "图1 市场规模与增速", "来源：XX 协会 2025")
doc.save("report.docx")
```

## 📈 图表函数

| 函数 | 用途 |
|---|---|
| `chart_market_size` | 规模柱 + 增速折线双轴 |
| `chart_market_share` | 份额环形图 |
| `chart_five_forces` | 五力雷达（1–5 分） |
| `chart_value_chain` | 产业链环节 / 利润池水平条 |
| `chart_stacked_trend` | 堆叠柱（份额或绝对量） |
| `chart_price_trend` | 多序列折线 |
| `chart_cost_decline` | 成本半对数下降曲线（cost 须全正） |
| `chart_bcg_matrix` | BCG 四象限气泡 |

## 📝 Word 排版与校验函数

| 函数 | 用途 |
|---|---|
| `add_heading` | 分级标题（1 / 2 / 3） |
| `add_para` | 正文段落（首行缩进按字符单位） |
| `add_bullet` | 项目符号条目 |
| `add_table` | 表头底纹、跨页重复表头、行不拆分 |
| `add_chart` | 居中插图 + 图题 + 来源行 |
| `add_source` | 单独来源小字行 |
| `set_cell_bg` | 单元格底色 |
| `configure_palette` | 一键切换主配色 |
| `validate_docx` | 成稿质量闸门：表头空单元格、列数不齐、图片超宽、标题越界等中文拦截 |

## 📁 目录结构

```
industry-research-deep-dive/
├── SKILL.md                      # 主方法论：三档输出、决策闸门、反幻觉规则、信源过滤
├── README.md
├── references/                   # 方法参考册（按需分层加载）
│   ├── data-sources.md           # 信源三层过滤与检索路径
│   ├── framework.md              # PESTEL / 五力 / SWOT / BCG 等决策框架
│   ├── indicators.md             # 分行业指标预警线库
│   ├── report-outline.md         # 三档报告骨架
│   ├── financial-model.md        # 单位经济 / 三表 / 估值口径
│   ├── script-api.md             # 脚本函数签名速查
│   ├── examples.md               # 示例与数据形状约定
│   └── extended-weapons.md       # 扩展决策武器（融资、组织、风险工程等）
└── scripts/
    ├── generate_report_template.py  # 8 个图表函数 + Word 排版 / 校验函数
    ├── requirements.txt
    └── skill_examples/            # 8 张示例图
```

## ⚙️ 依赖说明

- 仅出图表 PNG：`matplotlib`、`numpy` 即可；
- 生成 / 排版 Word：额外需要 `python-docx`（未安装时调用 Word 函数会给出中文提示，图表函数不受影响）。

## 🧠 方法论

调研框架、决策闸门、信源分级与反幻觉规则见 [`SKILL.md`](SKILL.md)；各专题方法册见 `references/`。脚本负责框架、出图与排版，事实判断仍需结合实时核实的数据。

## 📄 License

本项目基于 [MIT License](LICENSE) 开源。

## 🤝 Contributing

Issues 与 PRs 欢迎：补充行业指标库、图表样式、框架案例或使用示例都可以。提交前请确保 `scripts/` 下脚本可正常导入、示例图可复现。

## ⚠️ 免责

本仓库为方法论与工具库，输出的判断与数字不构成投资、经营或法律建议；具体决策须结合实时核实的数据与合规要求。

---

如果这个项目对你做行业判断有帮助，欢迎 **Star** 收藏 🌟
