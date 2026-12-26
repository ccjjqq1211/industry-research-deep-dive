# industry-research-deep-dive

行业调研与经营决策**方法论 + 报告骨架 + 图表/排版函数库**，决策导向：帮你判断「能不能进、进哪条路径、投入多少、什么条件下止损」，而不是堆砌一份漂亮但不落地的行研报告。

> **能力边界**：本仓库不内置联网检索、不自动取数、不一键生成终稿。市场规模、份额、政策等事实须由使用方先检索核实后填入；脚本负责框架、出图与 Word 排版。

## 目录结构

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
│   └── extended-weapons.md      # 扩展决策武器（融资、组织、风险工程等）
└── scripts/
    ├── generate_report_template.py  # 8 个图表函数 + Word 排版/校验函数
    ├── requirements.txt
    └── skill_examples/          # 8 张示例图
```

## 依赖与安装

```bash
pip install -r scripts/requirements.txt
```

- 仅出图表 PNG：`matplotlib`、`numpy` 即可；
- 生成/排版 Word：额外需要 `python-docx`（未安装时调用 Word 函数会给出中文提示，图表函数不受影响）。

## 快速上手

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

## 图表函数（8 个）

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

## Word 排版与校验函数

| 函数 | 用途 |
|---|---|
| `add_heading` | 分级标题（1/2/3） |
| `add_para` | 正文段落（首行缩进按字符单位） |
| `add_bullet` | 项目符号条目 |
| `add_table` | 表头底纹、跨页重复表头、行不拆分 |
| `add_chart` | 居中插图 + 图题 + 来源行 |
| `add_source` | 单独来源小字行 |
| `set_cell_bg` | 单元格底色 |
| `configure_palette` | 一键切换主配色 |
| `validate_docx` | 成稿质量闸门：表头空单元格、列数不齐、图片超宽、标题越界等中文拦截 |

## 输入校验

脚本对长度不等、空序列、NaN、五力越界、成本非正、BCG 越界、缺 label、表格列数不齐、图片不存在等情况给出中文 `ValueError`；份额合计偏差、growth 传小数等只告警不中断。

## 免责

本仓库为方法论与工具库，输出的判断与数字不构成投资、经营或法律建议；具体决策须结合实时核实的数据与合规要求。
