# 脚本函数签名速查与调用说明

> 对应文件 `scripts/generate_report_template.py`。本文件供快速查签名与数据形状，不必通读源码。
> 通用纪律：**先检索到真实数字再填入，禁止为出图编造数据**；每个图表下方在 Word 中用 `add_source` 标注来源。
> 所有图表函数已在入口做中文校验：长度不一致、类型错误、空数据、越界值都会抛出中文 `ValueError`，按提示修正入参即可，不再查看 matplotlib 原生英文栈。

## 一、环境与依赖

- 图表函数仅需 `matplotlib`、`numpy`；Word 排版函数额外需要 `python-docx`。
- 安装：`pip install -r scripts/requirements.txt`。
- 中文字体：脚本内置回退链（Noto Sans CJK → 文泉驿 → 微软雅黑/SimHei/PingFang → DejaVu），优先保证中文不出方块；Word 侧声明微软雅黑/宋体，最终以打开端系统字体为准。
- 直接运行 `python scripts/generate_report_template.py` 会在 `scripts/skill_examples/` 输出全部 8 张示例图用于核对；作为库被 `import` 时不产生任何文件。

## 二、30 秒最小上手（复制即用，不必先读全部签名）

```bash
pip install -r scripts/requirements.txt
```

```python
import sys; sys.path.insert(0, 'scripts')          # 按你的实际路径调整
import generate_report_template as R

# 1) 先出一张市场规模图（growth 传百分数：20% 写 20.0）
R.chart_market_size(
    years=['2023', '2024', '2025E'],
    values=[120.5, 186.0, 268.4],
    growth=[None, 54.4, 44.3],
    title='XX行业市场规模与增速（口径：中国，亿元）',
    save_path='fig1.png', unit='亿元')

# 2) 再拼一页 Word（path 传字符串或 pathlib.Path 都行）
from docx import Document
doc = Document()
R.add_heading(doc, 'XX行业概况', level=1)
R.add_para(doc, '结论先行：……（此处填你核实过的判断）')
R.add_chart(doc, 'fig1.png', '图1 市场规模与增速', '来源：XX协会2025')
doc.save('report.docx')
```

跑不通时，先看下方“四、常见入参错误对照”，中文报错基本直接告诉你怎么改。

## 三、八个图表函数签名（输出 PNG）

| 函数 | 用途 | 关键入参（必） | 可选参数与默认 |
|---|---|---|---|
| `chart_market_size` | 规模柱 + 增速折线双轴 | `years, values, growth, title, save_path` | `unit='亿美元'`；`growth` 为 `None` 或与 `years` 等长，无增速点用 `None` 占位；**单位是百分数数值，20% 传 20.0（不是 0.2）**；若误传小数（全部 ≤1.5）会自动 ×100 换算并弹中文警告，右轴刻度自带 % 号 |
| `chart_market_share` | 份额环形图 | `labels, sizes, title, save_path` | `center_text=''`；`sizes` 为百分数数值，合计明显偏离 100% 会告警提示核对口径 |
| `chart_five_forces` | 五力雷达 | `categories(5项), values(5项,1–5分), title, save_path` | 无；评分越界（<1 或 >5）直接拦截 |
| `chart_value_chain` | 产业链利润池水平条 | `segments, sizes, margins, title, save_path` | `margins` 未知处填 `None`，标签自动省略毛利率 |
| `chart_stacked_trend` | 堆叠柱（份额或绝对量均可） | `years, series_data, labels, title, save_path` | `ylabel='占比（%）'`；画绝对规模时务必显式传 `ylabel='市场规模（亿元）'` |
| `chart_price_trend` | 多序列折线 | `months, series_list, labels, title, save_path` | `ylabel='价格'`；系列数超过 4 时颜色/标记自动循环，不越界 |
| `chart_cost_decline` | 成本半对数下降曲线 | `years, cost, title, save_path` | `unit=''`；`cost` 必须全部为正，否则提示改用普通折线 |
| `chart_bcg_matrix` | 四象限气泡 | `bubbles, title, save_path`；`bubbles` 为 dict 列表 | 每项 `x∈[0,1]`、`y∈[0,100]`、`label` 必填；`color` 缺省按象限自动取色，`size` 可选 |

### 数据形状约定

- 一维序列：`years=[ '2023','2024' ]`，`values=[950, 1850]`，两者等长。
- 多序列：`series_data=[ [a1,a2], [b1,b2] ]`，`labels=['A','B']`；每个子序列与时间轴等长。
- BCG 单项：`{'x':0.8,'y':72,'size':1200,'label':'赛道名'}`（`color` 可省略）。

### 从检索结果到图表数据的衔接示例

检索得到表格后，先整理成规范 Python 列表再调用，不要把原始网页文本直接传入：

```python
from generate_report_template import chart_market_size, chart_bcg_matrix

# 1) 先确认口径（全球/中国、营收/出货量、年份），再填数
years  = ['2023', '2024', '2025E']
values = [120.5, 186.0, 268.4]          # 已逐个核实、标注来源
growth = [None, 54.4, 44.3]
chart_market_size(years, values, growth,
                  title='XX行业市场规模与增速（口径：中国境内营收，亿元）',
                  save_path='fig1_market_size.png', unit='亿元')

# 2) BCG 只对有 x/y 打分依据的赛道画；缺依据的先列入待核实，不硬画
chart_bcg_matrix(
    bubbles=[
        {'x':0.82,'y':70,'size':1400,'label':'明星赛道'},
        {'x':0.28,'y':55,'size':650,'label':'问题赛道'},
    ],
    title='XX行业细分赛道 BCG 定位',
    save_path='fig8_bcg.png')
```

## 四、Word 排版函数（生成 docx 时使用）

先 `from docx import Document`，`doc = Document()`，再依次调用；`add_chart` 会自动配图题与来源行。

| 函数 | 作用 | 关键参数 |
|---|---|---|
| `add_heading(doc, text, level=1)` | 标题（1 勃艮第红 16pt / 2 / 3） | `level` 1–3 |
| `add_para(doc, text, bold=False, indent=True)` | 正文段落（宋体 10.5pt、首行缩进、1.6 倍行距） | `indent=False` 用于表题等不缩进段落 |
| `add_bullet(doc, text)` | 项目符号条目 | — |
| `add_table(doc, headers, rows, widths=None)` | 表格（表头勃艮第底白字、跨页重复表头、行不拆分） | `widths` 为各列厘米宽列表 |
| `add_chart(doc, path, caption, source, width=6.2)` | 居中插图 + 加粗图题 + 来源行 | `source` 传来源文字即可，**不要再自带「来源：」前缀**，函数会自动补「数据来源：」 |
| `add_source(doc, text)` | 单独来源小字行 | 已含「来源/数据来源」前缀的文字不会被重复加前缀 |
| `set_cell_bg(cell, color_hex)` | 单元格底色（内部被 add_table 使用） | 颜色不带 `#`，如 `'7A1F2B'` |

## 五、常见入参错误对照（报错已是中文，此处给修法）

| 报错提示（节选） | 原因 | 修法 |
|---|---|---|
| “长度应为 N，实际为 M；请与坐标轴长度对齐” | 数据序列与时间/类别轴不等长 | 补齐或截齐到同一长度；缺失点用 `None` 占位（折线图），不要删年份 |
| “应为列表/元组，当前是 dict” | 误把字典整体传入 | 取 `list(d.values())` 或按函数签名展开 |
| “没有正值（全部为 0 或缺失）” | 规模/份额数据为空或全零 | 先检索填入有效数字；空数据不出图 |
| “五力评分应在 1–5 之间” | 评分越界 | 按 1（压力最弱）–5（压力最强）量表重打 |
| “份额合计与 100% 偏差较大”（告警） | 口径不一致或缺“其他”项 | 统一为可比市场口径，或补“其他”项 |
| “半对数图要求 cost 全部为正数” | 含 0/负值 | 改用 `chart_price_trend` 普通折线，或先剔除非正值 |
| “生成 Word 需要先安装 python-docx” | 缺该可选依赖 | `pip install python-docx`；纯出图可忽略 |
| 警告：growth 当前值为 […≤1.5…]，约定传百分数 | 疑似误传小数 0.2 | 改为 20% 传 20.0；本警告不阻断出图，但务必核对图上增速是否被读成 0.2% |
| “参数 xxx 含 NaN/无穷值” | 检索表空单元格/破折号被读成 NaN，会画成断柱/断线 | 缺失点填 `None`（折线断档）或整段剔除，不要留空 |
| “图片不存在：xxx”（add_chart） | 图片还没生成或路径写错 | 先调用 `chart_*` 出 PNG，再把保存路径原样传入 |
| “第 N 行有 X 个字段，但表头是 Y 列”（add_table） | 某行列数与表头不齐 | 对齐列数：多余字段删掉、缺列补空串 |
| “add_heading 的 level 仅支持 1/2/3” | 传了 level=4~9 | 改 1/2/3；更深层级用 level=3 加加粗正文 |
| 警告：add_chart 的 source 为空 | 图没标来源 | 补数据来源；示例数据可显式写“示例数据” |

## 六、图表与 Word 组装顺序建议（深度版）

1. 先完成数据检索与 `indicators.md` 指标对照，形成“图表数据小表”（年份 × 系列 × 数值 × 来源）。
2. 按 `report-outline.md` 深度版骨架逐章生成图表 PNG，每张图记录对应来源文字。
3. 用 Word 函数按章节顺序装配：标题 → 结论段 → `add_chart`（图题+来源）→ 表格；不要先堆图后补结论。
4. 长报告**分章节装配、逐章保存**，避免单次上下文过长中断。推荐做法：在同一个 `doc` 对象上按章追加内容，每写完一章 `doc.save()` 落一次盘（断点可续），最后另存终稿：

```python
from docx import Document
import generate_report_template as R

doc = Document()
# 第 1 章
R.add_heading(doc, '一、行业概况', level=1)
R.add_para(doc, '……结论先行……')
doc.save('report_draft.docx')          # 写完一章先存盘，断点不丢
# 第 2 章再用同一个 doc 继续追加（Path 对象也可直接传给 add_chart）
from pathlib import Path
R.add_chart(doc, Path('fig1_market_size.png'), '图1 XX市场规模与增速', '来源：XX协会2025')
R.add_table(doc, ['指标','数值'], [['市场规模','268亿元']], widths=[6,4])
doc.save('report_draft.docx')
```

5. **主色可改**：推荐调用 `R.configure_palette(primary='#1F4E79')` 一键覆盖主色（可选 `light/pale/accent`），后续所有出图自动用新色板；也可直接改脚本顶部常量 `BURGUNDY` 与 `PALETTE`。Word 表头底色需同步改 `add_table` 内写死的色值。

## 七、常用样式调参旋钮（应对“通用模板需按行业微调”）

| 想调什么 | 怎么改 |
|---|---|
| 图幅大小/宽窄 | 在调用脚本后、出图前改 `plt.rcParams` 或直接在 `chart_*` 函数内 `figsize=(9,5)`；竖版报告建议 7×4.5 |
| 出图清晰度 | 各函数 `dpi=150`；插入正式 Word 可把 `savefig(..., dpi=200)` |
| 系列配色 | 改顶部 `PALETTE` 列表，或给 BCG 气泡/价格折线逐系列显式传 `color` |
| 字号/字色 | 改顶部 `plt.rcParams['font.size']`，或单独改某图 `title` 的 `fontsize` |
| Word 图宽 | `add_chart(..., width=6.2)`（英寸），双栏报告改 5.5 |
| 表头底色 | 自动跟随主色 `BURGUNDY`；`configure_palette` 改主色后表头同步生效，无需单独改 |
