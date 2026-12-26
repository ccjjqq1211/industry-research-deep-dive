---
name: industry-research-deep-dive
description: 【能力边界】本技能是行业调研方法论 + 报告骨架 + 图表/排版函数库；不内置联网检索、不自动取数、不一键生成终稿，市场数字、份额、政策等事实须由执行方（宿主模型）先检索核实后填入。经营决策导向的可行性判断框架：帮你拍板"能不能进、怎么进、何时止损"，不是写投行报告。覆盖半导体/AI/新能源/医药/消费/文旅/高端制造/服务业等任意行业。三档输出：概览扫描版（快速摸清行业）、深度决策版（TAM/SAM/SOM 三层市场口径、候选路径六维打分、单位经济模型、推荐项+淘汰项、12周路线图与止损信号）、可行性紧凑版（小团队创业进入决策，6-9千字直给做什么不做什么）。内置开场5问闸门、反幻觉硬规则与[待核]标记、信源三层过滤与软文指纹、分行业指标预警线库。适用于：小团队创业进入判断、业务方向可行性、赛道筛选、要不要做某产品、切入路径与止损线决策；附带 PESTEL/五力/SWOT 等分析框架作为决策支撑而非目的。配套8类勃艮第红图表与 python-docx 模板。
license: MIT
compatibility: 需要 Python 3.8+；出图需 matplotlib、numpy，生成 Word 需 python-docx。不依赖特定模型或平台，可在任意能读取文件并执行脚本的 Agent 环境中使用。
metadata:
  author: ccjjqq1211
  version: "1.1.0"
  category: research
  language: zh-CN
---

# 行业调研与经营决策方法论（三档 · 决策导向）

> **本技能的第一性原理**：用户做行业调研，最终要的不是一份漂亮的行研报告，而是一个决策——**这个方向能不能进？进哪条路径？投入多少？什么条件下止损？** 所有分析框架（PESTEL/五力/SWOT/BCG）都是为这个决策服务的工具，不是目的。禁止为了堆框架而堆框架，禁止只描述行业不给结论。

## 定位与运行前置（先读，避免预期落差）

- **本技能是什么**：一套结构化调研**方法论 + 报告骨架 + 可复用图表/排版工具函数库**。它负责“先查什么、怎么判、如何成文、怎么防幻觉”，并提供 8 类图表与 Word 排版函数；**不内置联网搜索，也不自动一键产出终稿**——市场数字、份额、政策等事实仍需执行方（宿主模型）先检索核实再填入。
- **无联网/检索能力的环境**：深度版定量测算会缺数据，此时降级为“框架 + 待核实占位清单”，不得用模型记忆编造数字；概览版方法论与结构仍可使用。
- **脚本依赖**：图表需 `matplotlib`、`numpy`；Word 排版另需 `python-docx`。安装 `pip install -r scripts/requirements.txt`；纯出图可不装 python-docx。详细签名与报错修法见 `references/script-api.md`。
- **长报告防中断**：深度版篇幅长、检索轮次多，建议分章节检索与生成、逐章保存 docx 后再合并，避免单次上下文溢出导致中断。

## 〇、输出三档路由（先判档，再开工）

| 档位 | 触发场景 | 产出形态 | 篇幅/图 |
|---|---|---|---|
| **概览扫描版**（轻量） | "了解一下XX行业""这个赛道大概怎样""给个行业画像"、求职/入门认知、时间紧只要判断 | Markdown 结构化报告：行业全景→PESTEL→五力→供需与周期→主要玩家→风险→信源 | 约 3–6 千字、1–3 表，不强制生成图表脚本 |
| **可行性紧凑版**（小团队决策首选） | 创业进入、要不要做某产品、业务方向可行性、小团队/小本投入、要直给结论 | Word：决策硬约束→候选路径打分表→单位经济模型→推荐/淘汰→分阶段路线图→止损信号 | 6–9 千字、≥4 图、对比表+单位经济表 |
| **深度决策版**（重档） | 大额投入判断、要正式报告/Word、要完整测算与多路径比较 | Word 成稿：八大模块 + TAM/SAM/SOM + 三情景 + 路线建议 | 1.5 万字内按主题弹性、≥5 图 ≥5 表 |

**路由规则（决策优先，防止堆砌失焦）**
1. 点名"做深度报告/Word/测算"→深度决策版；点名"可行性/能不能做/怎么切入/小团队/创业"→**优先可行性紧凑版**，不要默认拉满八大模块。
2. 指令模糊（如"看看XX行业""分析下这个方向"）→先用一句话确认目的是**认知了解 / 经营进入（创业/新业务）/ 投资判断**，再执行。
3. **经营进入类任务，框架为结论服务**：PESTEL/五力/SWOT 用来回答"这个方向有没有机会"，回答完就停；不要为了凑框架把报告写成行业百科。
4. 单次报告核心框架不超过 3 个叠加，不把全部模型机械堆满。
5. **决策类任务必须给三样东西，缺一做不合格**：①推荐做什么 ②明确淘汰做什么及理由 ③什么条件下止损（可量化的失败信号）。

## 一、核心工作流（5 步）

### Step 1 · 界定范围与档位（开场闸门，动笔前对齐）

收到研究请求后，先用一句话向用户确认以下 5 项（缺哪项问哪项，不一次性轰炸；有合理默认值的用默认值并说明）：

1. **行业名称 + 细分口径**：明确到几级（如"申万二级·光伏设备"而非笼统"新能源"），写清研究边界含什么/不含什么。
2. **调研目的**：认知了解 / 经营进入（创业/新业务）/ 投资判断——目的决定后面重点板块的权重。
3. **地域与时间窗口**：全球 / 中国 / 某区域；数据截至哪一年。
4. **输出档位与格式**：概览 Markdown / 深度 Word / 可行性紧凑版（见上方双档路由表）。
5. **是否有本地资料**：用户已有的研报/财报/PPT 直接喂进来，能省检索、提高事实密度；没有就全走网络检索。

对齐四要素后再动笔：**结构主线、体例深度、交付格式、结论用途**。指令模糊时先一句话确认档位与目的，不擅自拉满流程。

### Step 2 · 多源数据并行检索（先搜实时事实，禁用模型记忆充当事实）

| 维度 | 权威来源类型 | 检索策略 |
|------|------------|---------|
| 市场规模 | 行业协会、券商研报、IDC/Gartner 等 | "行业名 + market size + 年份 + 增速" |
| 竞争格局 | 第三方机构、头部财报 | "行业名 + market share / ranking + Top5" |
| 技术趋势 | 顶会、头部发布、专业媒体 | "行业名 + technology roadmap + latest" |
| 产业链 | 上下游龙头财报、白皮书 | "行业名 + value chain + 利润率" |
| 政策环境 | 政府官网、行业协会 | "行业名 + policy / 法规 + 年份" |
| 价格/成本锚点 | 政府采购公告、B2B 报价、招标网 | "行业名 + 单价 / 造价 + 成交" |

**分轮下钻（六轮，每轮 1–2 个查询、并发内并行）**：基本盘总量 → 产业底数（产值/企业数/基地）→ 制度资产（标准/资质/试点）→ 供需与成本结构 → 对标案例与真实成交价 → 政策与头部最新动态。关键数字逐个核实，检索不到就标注"待核实"，不冒充已核实。

**信源三层过滤（强制，详见 `references/data-sources.md` 第四节）**：L1 域名信誉 → L2 软文内容指纹（5 条）→ L3 交叉验证；输出 P0 采用 / P1 待验证 / P2 丢弃留痕。

### Step 3 · 搭建分析框架

**概览扫描版**：行业全景 → PESTEL → 波特五力 → SCP → SWOT → 供需逻辑与周期 → 关键指标表 → 主要参与者与护城河 → 政策 → 三情景 → 风险表 → 信源。

**深度决策版（八大基础模块 + 增强模块）**，详见 `references/framework.md`：

**八大基础模块**
1. 执行摘要：可验证核心判断 + 3–5 个量化数据点 + 方法论说明
2. 行业概况：定义边界 + 产业链图谱 + 核心痛点
3. PESTEL 分析：政策/经济/社会/技术/环境/法律六维
4. 市场规模、测算逻辑、周期属性与生命周期：Fermi 双路径测算 + TAM/SAM/SOM 三层口径 + 三情景预测
5. 竞争格局、五力分析与商业模式四维拆解
6. 产业链价值分配、BCG 与产业三步法
7. KSF 关键成功因素与趋势预判
8. 风险提示、观察信号与估值/投入产出视角

**高风险板块先提纲、后正文（深度版强制执行）**：
竞争格局（模块5）和市场规模（模块4）是两个最容易翻车、算错代价最大的板块。写到这两块前，**先交 6–10 行提纲给用户确认，批准后再写正文**，不要直接闷头出全文。提纲至少说清：
- 市场规模：测算方法（需求导向 / 供给导向 / 引用权威报告）、TAM/SAM/SOM 边界、保守/中性/乐观三情景的核心假设；
- 竞争格局：竞品按什么逻辑分组（商业模式 / 客户群 / 技术路线 / 出身）、用什么图定位（2×2 矩阵 / 份额条形 / 雷达）、有没有遗漏的关键玩家。
用户确认后再展开，避免方向错了整篇返工。

**市场规模章必给三层口径 + 三情景（不许只甩一个数）**：
- **TAM**（完全饱和时的年销售额）/ **SAM**（当前可服务市场）/ **SOM**（本玩家可获得份额）三层边界，每层写清含什么不含什么；
- 测算必须列公式和每个变量的来源/假设（如 市场规模 = 目标客户数 × 渗透率 × 客单价），不能只给结论；
- 未来 3–5 年预测强制三情景表（保守 / 中性 / 乐观），每情景写清前提假设，**禁止无假设地写"预计未来 5 年 CAGR≈15%"这种单一线性外推**。

**技术分析深度按行业类型自适应**：
- **硬科技行业**（半导体/AI/新能源/医药/高端装备/新材料）：技术路线对比写成表（2–4 条路线 × 原理一句话 / 关键性能 / 成本量级 / 适用场景 / 代表团队 / 主要短板），并展开 2–3 条核心路线的原理与商业化判断；
- **消费/周期/普通服务业**（餐饮/零售/服装/钢铁/水泥/旅游/教培）：技术部分 1–3 段简述即可，不做无用的论文级深挖。

### 决策收敛（经营/创业决策类任务必做，投研概览版可跳过）

行业调研的终点不是"行业怎么样"，而是一个明确判决。分析完所有板块后，必须收敛成下面这套东西，缺一做不合格。

> **分层加载（降上下文占用）**：以下为行业调研与进入决策主线武器。融资交易条款、组合仓位/对冲、组织 HR、工程 SRE、合规风险工程、垂直领域深档等与主线关系较弱的武器已剥离到 `references/extended-weapons.md`；仅当任务明确对应这些场景时再按需检索，常规行业调研不加载该附录。

**⓪ 证据成熟度闸门（出判决前先过，不够格自动降级）**：
经营进入类任务，先盘一下用户手上有几层证据。没证据不是不能分析，是**不能直接给 GO**——

| 层级 | 判据 | 含义 |
|---|---|---|
| L1 | 能不能立刻列出 10 个真实目标客户的名字/网名/公司名 | 列不出=还在空想阶段 |
| L2 | 能不能说清 3 种现有替代方案 + 1 种付费替代（用户现在花钱解决这个问题的土办法/竞品） | 说不清=痛点没摸到 |
| L3 | 过去 12 个月有没有见过任何人为这个问题付过 ≥50 元（任何形式：咨询、工具、服务、课） | 没见过=需求未被验证 |
| L4 | 过去 7 天有没有 ≥1 单预付款/已签合同，或 ≥3 个真实付费用户在跑类似方案（不含赠送/试用） | 没有=还没收到市场的钱 |

**闸门规则**：
- L4 已达成 → 正常进入①-⑩完整判决，重点放在"怎么做得更好、怎么止损"；
- 只有口头想法、零付费证据（L1-L3 都空）→ **禁止直接给 GO**，判决最多到"有条件 GO"，且前置条件必须写成"先完成⑧最便宜测试"，并把"7 天内完成 N 个客户访谈 / 收到 1 单预付款"列为第一个 Kill criteria；
- L1 都列不出客户名字 → 连"有条件 GO"都不给，直接 DEFER：先去列 10 个真实客户名字再说，别写商业计划书。
- **禁止**：跳过闸门直接打分；把"用户语气积极/研究很深/准备充分"当成证据；用"我先给你几点风险预警"软化一个没证据的想法。

**① 五视角 H/M/L 评分矩阵**：从五个独立视角给本方向打分（高/中/低），每格一句话理由——

| 视角 | 看什么 |
|---|---|
| 市场与产品 | 真实付费需求？竞品是否已做？差异化在哪？ |
| 财务 | 启动成本、到首笔收入时间、单位经济、烧钱速度 |
| 运营就绪度 | 现有团队/资源能不能干？缺什么关键人？ |
| 战略匹配 | 和已有资源/能力是否协同？机会成本是什么（做了这个就不能做什么） |
| 风险 | 最大失败模式、合规红线、可逆性 |

**② 按规则出四档判决（不要和稀泥）**：
- 3 个以上 High、0 个 Low → **GO（做）**，且整体信心 ≥70% 才能推 GO；
- 2 个以上 High、有 1 个 Low → **有条件 GO（先解决那个 Low 再做）**；
- 2 个以上 Medium、无 High → **DEFER（暂缓，等触发条件）**；
- 2 个以上 Low → **NO-GO（不做，记录理由）**；
- **任何一个视角出现"会杀死公司"级风险（合规坐牢、赔到破产、法律责任）→ 无条件 NO-GO，不管其他分多高**。
（KILL 判决必须引具体证据，不能凭直觉。）

**②.5 常见合理化借口黑名单（听到就戳破）**：
- ❌"这个市场很大" → TAM 没有 SAM/SOM 就是废话；
- ❌"没人在做这个" → 没人做通常是因为这是个坑，先问为什么；
- ❌"我们只要拿到 1% 市场" → 这不是战略，是许愿；
- ❌"先发优势" → 先发者通常死，执行才赢；
- ❌"做出来用户自然会来" → 分发比产品难十倍；
- ❌"我们不一样" → 每个创始人都这么说，拿证据来。

**③ 怀疑论拷问（8–12 个，每个必须产出"→计划改什么"）**：不能只列风险，每个拷问必须落到具体修改。至少过这几个攻击面——
- **痛点分量化**：目标痛点打两个分——发生频率（1-10：10=每天多次/1=每月一次）× 强度（1-10：10=造成财务损失/1=<5分钟小麻烦），乘积 ≥20 才值得做，10-20 需再验证，<10 直接放弃；
- **真实付费需求 vs 嘴上说有用**：区分"用户说这个听起来不错"（红旗）和"用户在论坛/Reddit/差评里主动找解决方案、甚至已经付钱给替代品"（绿旗）；只问"你会不会用"不算证据，要看有没有人已经为类似东西付过钱；
- **免费替代品**：人们现在用什么土办法凑合？（表格/微信群/纸质）真正的对手常是免费 workaround 不是创业公司；
- **切换催化剂**：客户为什么要从现有方案切到你这？说不出具体理由（价格10x/集成更好/解决特定人群痛点/体验断层式提升）就别做——"更好的产品"没有切换理由就是孤儿产品；
- **Feature not a company**：这个想法能不能被现有产品（微信/抖音/成熟 SaaS）做成一个功能？能就直说；
- **冷启动**：第一个用户第一天打开看到什么？全国铺开还是单城打透？
- **付费意愿**：谁签字付钱？预算科目在哪？付钱的人 ≠ 用的人时要两手抓；
- **平台/AI 依赖**：平台改规则或基础模型变强变便宜后，产品是"受益"还是"被吸收"？价值要落在工作流/私有数据/集成，不是薄薄一层 prompt；
- **时机**：为什么是现在？之前谁试过、怎么死的、这次有什么不同；
- **规模诚实**：算一个最理想试点打满能赚多少，乘 5 年能复制几个——这是个 $2M 小生意还是 $200M 生意？直说，别包装。

**④ 假设清单四分类 + 可逆性（决策类必做）**：把整个计划押宝的假设抽出来，按四类列——**Value（用户真有这问题且愿付钱）/ Usability（用户真能用起来）/ Viability（单位经济算得过来）/ Feasibility（我们团队真能做出来）**。每条打两维：信心（高=已验证/中=方向对没验/低=纯假设）× 影响（关键假设错了整个计划垮=Critical）。**低信心×高影响 = 必须最先验证的赌注**；并评估可逆性——如果第 3 个月发现错了，能不能 pivot？钱已经花了吗？不可逆的赌注要验证最狠。

**⑤ 单位经济健康度三档判定**：
- **Viable**：在合理（非乐观）假设下单位经济成立；
- **Risky**：单位经济要靠"乐观假设"（转化率翻倍、获客成本减半）才成立；
- **Broken**：任何合理假设下都不成立——直接 NO-GO。
（公式硬记：LTV = (ARPU × 毛利率) / 月流失率；CAC = 销售营销总投入 / 新客数；CAC 回本 = CAC / (ARPU × 毛利率)，<12 月可接受、<6 月优秀。LTV/CAC 五档：<1:1 每客亏钱停投、1-2:1 勉强、2-3:1 临界、3-5:1 健康、>5:1 要么极高效要么没投够增长。**纸面赚钱但现金为负会破产**——利润是会计概念，现金才是现实，必须单独算现金流和跑道月数。定价：**价值定价，在"次优替代方案"和"客户感知价值"之间**，别照竞品定价（抄的是别人的战略不是经济模型），别成本加成；别定 $9 这种超低价（假验证+以后难涨价）。）

**⑤.5 收入只有四个杠杆，别瞎找**：客户数 / 客单价 / 购买频次 / 单价。四个各 +10% = 总收入 +46%（不是 40%，是乘积）。哪个杠杆对你当前生意影响最大就先动哪个，通常涨价是杠杆最高的。

**⑥ 三情景概率化（不要随便写三档）**：乐观 20% / 基准 55% / 悲观 25%，每档写清触发条件。**悲观情景要联动考虑**——衰退往往同时压收入、堵融资、推高流失，不能当成三个独立事件分开乐观；并预置三级应急预案：Level 1 Trim（砍 5–10%，冻结非关键招聘/砍差旅）、Level 2 Reduce（砍 10–20%，营销砍 30%/外包裁员）、Level 3 Survive（砍 20–30%，裁员/砍项目），每级写清楚什么触发阈值、谁拍板。

**⑦ Kill criteria（带日期的可证伪止损线）**：2–3 条，花钱之前就写死，例如"第 8 周自有景区内容带客 <3 组到店 → 停"、"第 6 个月月活付费客户 = 0 → 这是功能不是公司，停"。

**⑧ 最便宜测试**：明确指出那个"用时间而非钱就能证伪最大假设"的实验是什么，并写清"它没过之前，不许写代码/不许开发"。MVP 三条硬纪律：①**10x or Bust**——只比现有方案好 2 倍克服不了切换成本，要找 10x 改善点（快10倍/便宜10倍/简单10倍）；②**4–12 周规则**——超过 12 周的 MVP 就不是最小了，砍；③**Wizard of Oz / Concierge MVP**——先人工在背后交付服务（假装有技术），验证有人真付钱再写代码，别先造轮子。砍功能时要 Kill Your Darlings：每个功能必须映射到一个已验证的痛点，映射不上的一律砍。

**⑧.5 走之前先想好 BATNA**：进谈判/签合同/做大额投入前，先写清楚"如果这件事谈不成，我下一步走什么"。没有 BATNA 的一方会在压力下接受烂交易；不要 splitting the difference（对半折中是双输），没好交易就不做。

**⑨ 失败叙事要具体到数字**：写失败模式时禁止写"市场接受度不够""增长不及预期"这种空话。要写成"第 X 个月，因为 [具体触发事件]，导致 [第一后果]，进而 [第二后果]，我们在 [什么信号] 才发现，但那时已经 [不可逆后果]"——有数字、有连锁、有发现点。

**⑩ 对标案例要归因分解**：分析别人成功案例时，拆成"产品能力 / 市场时机 / 个人IP或资源 / 运营执行"四份，明确哪些是可复制的方法，哪些是运气、时机、不可复制的禀赋（创始人自带流量、特定窗口期）。不要把别人的运气当成自己的方法论。

**⑪ 先判问题类型再选解法（Cynefin 五域）**：动手前先归类问题，不同域用不同响应——Clear（用 best practice）/ Complicated（找专家分析）/ **Complex（只能 Probe→Sense→Respond，safe-to-fail 小实验，禁止分析预测）**/ Chaotic（先 Act 稳定再说）/ Confused（先拆子问题）。最常见错误是用 Complicated（分析）应对 Complex（该跑实验）；"best practice"只在 Clear 域有效。

**⑫ Outside View / Reference Class Forecasting（用基率不用故事）**：预测任何时间/预算/成功率时，先找同类参考类，以 base rate 为锚再微调。硬规则：**N<30 不具统计功效**（N=10-30 只能给宽 CI）；从 base rate 调整幅度**≤30%**（不能从 5% 直接调到 80%）；只有强 differentiator（同类 track record / 结构性护城河 / 早期 cohort 证据）才值得调，弱 differentiator（团队质量、计划写得好、上次失败的教训——所有失败项目都这么觉得）**不调整**；极端表现（种子轮 $10M ARR）用回归均值公式 Predicted = Mean + r×(Observed−Mean)，r = skill/(skill+luck)，不外推。Reversal Test："如果别人拿同样理由说自己独特，我信吗？"不信=你在 special pleading。

**⑬ Decision Journal + 保留异议 + 90 天复盘**：每个重大决策必须写签字 memo（Chose/Rejected+理由、Success criteria 带 metric+threshold+timeframe、Kill criteria、Review checkpoint）。**反对者原话逐字保留，不许总结**——kill criteria 触发时当初的异议往往是对的。90 天自动 post-mortem；区分 raw transcripts（原始辩论，不回灌未来决策）vs approved decisions（签字 memo，才回灌），防止把"未决辩论"误当"已决事实"。

**⑭ 决策健康分 + 下注大小纪律**：拍板前过 8 项 checklist（问题清晰度/备选方案数含 do nothing/证据质量/偏差觉察/可逆性/利益相关者挑战/二阶效应/时间投入是否匹配），每项 1-5 分——**≥32 强推、24-31 补短板、16-23 减速、≤15 停手**。下注用 half-Kelly 或 quarter-Kelly，永远不下 full Kelly。安全垫（Margin of Safety）分档：稳定业务 ≥30%、周期/不确定 ≥50%、投机 ≥70%。

**⑮ Fresh-Context 反锚定（给 reviewer 不喂结论）**：长会话中假设会悄悄变成"事实"。非平凡决策落地前，开 fresh subagent 做对抗复审——**只给 artifact + contract，绝对不给你的 CLAIM/结论**（给了等于让对方背书）。反锚定信号：**≥2 个独立 voice 联合反对你的初始立场 = 真实信号，不是噪音**，必须保留最强异议即使你否决它。3 轮硬上限；若 reviewer 提了实质问题但你 classified 为 actionable 的是 0 → 你在自欺（doubt theater），升级给用户。

**⑯ Red-Team 收敛阈值 + Steelman 纪律**：对论点做军事级红队时，把主张拆成原子 claim 后并行多 agent 攻击。**≥5 个独立 agent 命中同一点 = Critical**；3-4 = Significant；1-2 = 个别洞察。Steelman 必须 8 点、每点 12-16 字，目标让原作者说"对，这就是我的论点"；然后反论必须击败这个 steelman，不是 strawman。

**⑰ Pre-Mortem 五因分类 + Monkey/Pedestal**：把"计划已经失败了"当既成事实倒推，强制按五类生成原因——**明显原因**（大家怕但不敢说）/ **慢漏原因**（几个月悄悄侵蚀）/ **错假设**（我们最自信的那条）/ **外部意外**（市场/竞品/政策）/ **人事原因**（组织结构而非个人能力）。每条按 Impact × **Blindness**（团队现在多不察觉）两维排序，不只看概率。Google X Monkey Test：每个计划都有一个 monkey（最不确定、最关键的假设），其余都是 pedestal——问"这一条不成立其他都白搭吗？最便宜最快的实验是什么？"响应四选一：改计划 / 设 trigger 监控 / 预先准备"若 X 则 Y" / 睁大眼睛接受——全归到第 4 类不是 pre-mortem 是 rationalization。

**⑱ Deal Breaker 8 条硬清单（尽调/投资必查）**：任一命中直接 NO-GO，不管其他分多高——① 单一客户 >30% 收入；② 关键人依赖（某人走公司塌）；③ 未披露负债（诉讼/税务/表外）；④ 市场结构性萎缩；⑤ 技术死路；⑥ 监管不合规即将被执法；⑦ **现金 runway <6 个月且无明确下一轮 path**；⑧ 负面参考信号（客户加速流失/Glassdoor 恶化/关键人离职）。DD ≠ Deep Dive：DD 是做决策必须给 verdict，不能"了解一下就完了"。

**㉒ 资本配置纪律（NPV/IRR/Build-vs-Buy）**：投资额 >$25K 或周期 >12 月必须跑 NPV；discount rate 8-15%（中小企业）。**Hurdle rate 分档**：稳定业务 10-15%、成长投资 20-25%、高风险 30%+。Payback 红线 <3 年；>设备寿命 80% = marginal。**Build vs Buy**：vendor 做到 ≥80% 好且 <50% build 成本 → 买。所有乐观收入预测必须跑 50% downside 作为决策主输入；NPV 为负的项目要明确写战略理由和 review date，否则不批。

**㉔ PMF 40% 阈值 + 留存曲线形状诊断**：
- **Sean Ellis PMF 测试**：问"如果再也不能用这个产品你会怎样？"，**≥40% 回答"非常失望"** 才算 PMF（Superhuman 到 58%）。
- **W1→W4 留存 ≥40%**、trial win rate >30%、销售周期在缩短、win rate >30%——不达标别 scale 营销。
- **留存曲线形状**：健康 = 跌一段后**渐近趋平**（hold at some % forever）；垂死 = 一直向 0 滑。**如果曲线趋近 0，这是 PMF 问题不是增长问题——加投放只会烧钱买更多会流失的人**。
- 激活指标挖掘：找高 30 天留存用户前 7 天做了什么低留存用户没做的事（Facebook=10 天加 7 好友、Slack=团队发 2000 条消息）。
- 按商业模式 churn 分档：B2C freemium D30 10-15%、B2B SMB 月 3-5%、B2B Enterprise 月 1-2%。

**㉕ Mom Test 客户访谈三铁律 + 成功标准**：
- 三铁律：① **谈他们的生活/工作，不谈你的 idea**（你一提方案对方就从"分享真相"切到"礼貌表演"）；② **问过去具体行为，不问未来假设**（"上次什么时候…"不是"你会不会…"）；③ 说 <20% 听 >80%。
- 最少访谈 **5-10 人**；只聊 2 人就 build 是确认偏误。
- 5 条成功标准：听到具体故事（"上周二花了 3 小时"）而非泛泛抱怨；过去行为而非假设愿望；3+ 独立访谈出现相同痛点；**你被惊讶到**（若全程符合预期=你在问诱导性问题）；能逐字引用客户原话。
- 失败问题判定：不管你做什么回答都是"是"的问题 = leading，重写。

**㉖ 定价工程（Good-Better-Best + Van Westendorp + 折扣纪律）**：
- **三档收入配比**：Good 10-20%（转化入口）、Better 50-70%（甜区/利润，锚点位）、Best 20-30%（锚定/企业版）。中间档是入门档 **3-4 倍**，顶档是中间档 2-3 倍——让中间档成为显然选择。
- **Van Westendorp 四问**输出 PMC（太便宜门槛）→ PME（太贵门槛）= 可接受价格区间；OPP = 最优价点。剔除逻辑不一致样本（"太便宜<便宜<贵<太贵"顺序乱的直接删）。
- **Freemium 经济学**：(免费转付费率 × LTV) > (CAC + 每免费用户支持成本)；benchmark 免费转付费 2-5%、Free Trial 15-25%、需 LTV ≥$500 才撑得起 freemium。
- **折扣纪律**：量 10-30% / 年付 15-25% / 竞品切换 20-40% / 战略参考客户最高 50%。客户没说清价值、无竞争压力、谈判早期、deal 不够大——**四种情况绝不打折**；折扣获取的人流失率是全价客户 ~2x。
- **涨价节奏**：每 12-18 月一次，提前 30-60 天通知，老客户 grandfather 6-12 月，涨后 90 天盯 churn。1% 定价改进 = 11% 利润改进（McKinsey）。
- **Rule of 100**：价格 <$100 用百分比折扣（"20% off"），>$100 用绝对金额（"$50 off"）。

**㉗ GTM 模式选择 + 企业单健康度**：
- **按 ACV 切模式**：$1-10K ACV 走 PLG；$10-50K 切 sales-assisted（自助发现+销售按使用信号介入）；>$50K 全销售流程（demo→POC→法务安全→执行发起人）。PLG 可行性三问：用户能否 <10 分钟无文档拿到价值？能否自助实施？buyer=user？任一为否 → sales-led。
- **渠道经济 kill**：CAC > (LTV×margin) → 4 周内 kill；90 天留存 >60% 才 3x 加预算。
- **MAP 3 周规则**：Mutual Action Plan 超过 3 周没更新 = 死单（11 年经验从没见过 stale MAP 还能 close）。
- **EB（Economic Buyer）验证 6 问才能发 proposal**：见没见到 EB？EB 是否用自己的话认同问题？认同成功指标？知道价格区间？知道时间表？任一为"否"→ 别发 proposal。champion 挡你见 EB = 红旗。
- **Personal Win 映射**：每个干系人画 Professional Win / Professional Risk / Personal Motivation（新官上任需 quick win、预算削减需 justify、刚被 vendor 坑过更风险厌恶）。Generic pitch = business case，personal win pitch = career case。

**㉘ 销售运营 benchmark**：
- **速度到钱**：5 分钟内联系 = **21x** 概率 qualify；30 分钟后转化掉 10x；24 小时后基本冷。
- **Pipeline Coverage 3-5x 配额**；Win rate 新销售团队 20-30%、成熟 30-40%。
- **销售周期**：SMB 30-60 天、Mid-market 60-120 天、Enterprise 120-270 天。漏斗分阶段率：Lead→Opp 10-20%、Opp→Demo 50-70%、Demo→Proposal 30-50%、Proposal→Close 20-40%。
- **Ramp 数字**：SDR ramp ~3.2 月、AE 6.2 月；阶梯 quota ramp 25/50/75/100% over successive quarters；day-30 认证 gate、day-60 coached improvement、day-90 self-sourced pipeline——**三个里程碑全缺 = 必须决定辞退，不要"再看看"**。
- **空日历法则**：inbound 已经填满 AE 日历就直接删掉 SDR+AE split 选项——留着会变成 headcount。

**㉙ 流失/扩张运营 playbook**：
- **取消流 offer-to-reason 映射**：嫌贵 → 20-30% off × 2-3 月（**别给 50%+，会训练用户专门等折扣**）；用得少 → 暂停 1-3 月（60-80% 会回来）；缺功能 → 路线图预览+时间线；竞对 → 对比页+折扣；技术问题 → 立即转支持。Save rate 目标 25-35%。
- **健康分权重**：登录频率 0.30 + 功能使用 0.25 + 支持情感 0.15 + 账单健康 0.15 + 互动 0.15；80-100 健康 upsell、60-79 check-in、40-59 干预、0-39 个人 outreach。
- **Dunning 重试节奏**：失败后 24h → 3d → 5d → 7d；soft decline recovery 50-60% 为优。
- **使用触发扩张**：用量达 plan limit 80% → 即时 in-product 升级提示；邀请 3+ 队友 → 24h 内推 team plan；feature gate 撞 3 次 → 第三次给 preview；用量 MoM 增长 >20% → CSM 出扩张提案。
- **特征粘性**：用 3+ features 的用户留存是只用 1 个的 **5x** → onboarding 要推到 3+ feature。

**㉚ 定位语句 + Win/Loss 触发线**：
- **Moore 定位模板**：For [target] that need [pain], [Product] is a [category] that [measurable outcome]. Unlike [real alternative], we [defensible differentiation]. 差异化必须可量化（"10h→1h"不是"提升效率"）。
- **差异化质量闸门**：竞争对手能在 **6 个月内抄走吗？能 = 不是真差异化**。Feature 可抄，outcome 时间差不可抄。写好后读给 5 个目标客户听，没人说"对这就是我"→ 改。
- **Win/Loss 访谈触发线**：每个 >$50K ACV 丢单、每个 >6 月客户 churn、每个竞争性 win 都要访谈；**不能是跟过单的 AE 自己去问**（太近客户不说真话），由 CS/产品/外部研究员做。
- **Red flag 表**：竞品在你核心 segment win rate **>50% = 根本 positioning 问题**（不是 sales 问题）；同一异议"竞品有 X"出现 5+ 次 = 真功能 gap；竞品融资 >$20M 且打你 ICP = 他们有 12 个月弹药。

**㉛ 实验纪律（A/B 测试 + 2 周循环）**：
- **硬闸门（缺一不可才上线）**：假设锁定、主指标冻结、样本量算好、测试时长定好、护栏指标设好、追踪验证过。
- **护栏指标**：必须有一组"不许显著恶化"的指标；即使主指标赢了，护栏挂了也不能上线。
- **样本量参考**：基线 10%→11%（1pp 绝对提升），alpha=0.05、power=0.8，每变体需 **14,745 样本**；流量不够就别测。
- 测试中禁止：提前 peek、中途改变体、加新流量源、重定义成功标准。
- **2 周实验循环**：单变量、2 周出信号；成功 1 周内 3x 加资源，失败立刻 kill；每个成功实验必须写成 playbook 才能 scaling。决策用 70% 信息即可。

**㉜ 竞品分析证据三层纪律**：
- **三层证据分离**：Observed（源+日期）/ Inferred（标注信心）/ Implication（写成问题或选项，不写结论）。
- **"Not observed ≠ absent"**：功能没在网站上看到，写"截至 YYYY-MM-DD 在 [页面列表] 未观察到"，**不要写"他们没有"**。公开定价页没写 ≠ 免费也 ≠ 贵。
- **永远不要推测动机**：记录"他们把 SSO 移到 Enterprise 档"，不要写"因为他们要往上走"——除非他们公开说过。
- **归因纪律**：拐点需持续 **≥2 个月**才算 inflection；6 周内多个动作算一个 cluster，归因给 cluster 不归因给单个动作；<18 个月数据或该渠道 <6 个动作时**拒绝下结论**。
- 长投广告 45 天以上 = 大概率跑得动（不是证明）；新上的广告不下结论。

**㉝ 董事会沟通纪律 + 坏消息预通报**：
- **Three Things 叙事**：What's working（2-3 个动量点）+ What's not（1-2 个具体缺口，不可含糊）+ What we're doing about it（具体变更+时间线）。
- **4 层指标层级**：North Star（1 个）→ Drivers（3-5 个先行指标）→ Health（3-5 个运营健康）→ Red Flags（2-3 个阈值，跨过即触发战略讨论）。**指标季度间不可换，换了=信任崩塌**。
- **坏消息预通报**：正式董事会前 48-72 小时，先找 lead director 单独通气，让他帮你在董事会定调；坏消息四要素：What happened（一句话不防御）→ Why（根因不甩锅）→ Impact（诚实量化）→ Plan（动作+owner+时间线）。
- 投资人邮件无回复跟进节奏：Day 5 软提醒 → Day 10 加值 → Day 21 体面收尾；最多 3 次。禁用"explosive growth/game-changer/in progress/coming soon"。

**㉞ Moat 量化 + Opportunity vs Startup 双分 + 矛盾检测器**：
- **Moat 0-80 分**：≥50 堡垒 / 30-49 扎实 / 15-29 窄 / <15 无护城河。只评**已存在**的 moat，"我们将积累数据"不算数据 moat。一个资金充足、领先 18 个月的竞品能复制吗？100 客户时什么变得结构性难复制？1000 呢？
- **Opportunity Score vs Startup Score 分开打**：市场好（高 opportunity）不等于创业公司能赢（低 startup score）——"做一个更好的 Stripe"机会大但 startup score 近零。
- **时间到第一笔钱按市场类型**：B2C SaaS 30-90 天；B2B SMB 30-60 天；B2B 中端 60-180 天；B2B 企业 6-18 月（没 traction 别从企业开始）；开发者工具 14-45 天；marketplace 90-180+ 天。
- **矛盾检测器**：痛点高但市场增长=改进机会不是替代；痛点高但无竞品=蓝海还是坟墓（查是否多个失败案例）；趋势涨但社区沉默=新还是噪音；竞争密集但痛点仍高=没人真正解决。

**㉟ Musk 五步 + Grove TRM + Bezos 70%**：
- **Musk 五步严格顺序**：质疑需求 → 删除 → 简化 → 加速 → 自动化。关键诊断：如果你已经在第 4/5 步，回头跑 1-2；**"如果删完之后没加回至少 10%，说明你删得不够"**。
- **Grove Task-Relevant Maturity（按任务而非头衔）**：低 TRM = 指令式；中 = 双向目标；高 = 只设目标不插手。**高管做新任务时 TRM 是低的，别按头衔管**。
- **OKR 反模式**：KR hitting 70% 算强结果；**每个 KR 都 100% 完成 = 目标定得不够野心**。
- **Bezos 70% 规则**：掌握 70% 想知道的信息就拍；等 90% 通常太晚。可逆决策快做，不可逆决策慢做（双向门 vs 单向门）。

**㊱ 风险登记册 5×5 + PESTEL 外扫 + Act/Watch 40/60**：
- **概率 5 档**：<10% / 10-30% / 30-50% / 50-70% / >70%。**影响 5 档**（按 schedule/cost/quality 三维）：<1 周/<5%/轻微 … >3 月/>40%/致命。风险分 = P×I（1-25）：1-4 Low 接受监控、5-9 Medium 主动管理、10-14 High 优先关注、15-25 Critical 立即行动。
- **内外风险都要扫**：内部 Desirability/Usability/Feasibility/Viability 4 维 + 外部 PESTEL 6 维（政治/经济/社会/技术/环境/法律）。只扫内部不扫外部="我们验证了需求——发！"然后 6 个月后监管杀掉。
- **Act/Watch 强制分**：每个风险要么"立刻做"（跑测试/改计划/补缺口）要么"开始跟踪"（设触发阈值+复盘节奏）。**全部标"立刻做"=没有优先级**。每个 act-now 必须有具体第一步：谁、什么时候、怎么算解决。"跑个测试"不是第一步。

**㊲ 咨询三招：Issue Tree + MECE + 金字塔原理**：
- **Issue Tree 规则 of 3**：每个分叉只分 3 个子问题（2 太单薄、4 太散）；树深度封顶 2 层（再深就是分析瘫痪）；每个叶子必须是可证伪的具体问题（"客户会不会因为 A 切换"），不是名词（"客户行为"）。
- **MECE 单维度四分解模式**：流程步骤 / 组分构成 / 时间先后 / 决策选项——一次分类只用一个维度；穷尽不了就加"其他"兜底（其他 >20% 说明分类漏了）。
- **金字塔原理**：结论先行，下挂 2-3 个 MECE 论据（不允许 1 个论据也不允许 4 个以上）；每段第一句即该段结论；写完逐段自检"删了这段会不会影响主线？"会影响=位置错了。

**㊳ 组合优先级打分刻度（RICE/WSJF/ICE/MoSCoW/三地平线）**：
- **RICE = (Reach × Impact × Confidence) ÷ Effort**：Impact 五档 3.0/2.0/1.0/0.5/0.25（不是 1-5）；Confidence 三档 1.0/0.8/0.5；Effort 用人月。
- **WSJF = (User Value + Time Criticality + Risk Reduction) ÷ Job Size**：四项各 1-20；Job Size 反向（<3 月/<$500K/<5 人 = 16-20；>12 月/>$2M/>20 人 = 1-5）。Time Criticality 高的小项目常反超 User Value 高的大项目。
- **ICE = (Impact+Confidence+Ease)/3**，每项 1-10；>7 High / 5.5-7 Medium / <5.5 Low。
- **MoSCoW 预算**：Must ≤60% / Should ≤20% / Could ≤20%；Must >60% = 范围过大；Should >30% = 范围蔓延。
- **三地平线资源分配**：H1 核心 0-2 年 / H2 新兴 2-5 年 / H3 转型 5+ 年；成熟期 70:20:10 / 成长期 50:35:15 / 探索期 30:40:30。
- **Fixed Appetite 反估时**：先定"业务最多愿投多久"（如 6 周），再压缩 scope fit 这个窗口，而不是问"这个要做多久"——避免 planning fallacy。

**㊴ 多假设贝叶斯更新（CPS 鉴别诊断轮）**：
- **先列 Top 10 候选假设**，每个给先验概率；每条证据打 LR（似然比）：pre-test odds × LR = post-test odds。不允许"感觉更像了"，每条证据必须挂带出处的 LR 值。
- **Must-not-miss 强制清单**：哪怕概率极低，"不能漏死"的选项（类比胸痛里的主动脉夹层/肺栓塞）必须显式列出并逐条说明排除证据。
- **每轮结束强制问**："有没有不在 Top 10 里、却能解释全部现象的统一诊断？"——贝叶斯更新只能在已有假设间重分配概率，真凶不在候选集里时，再多 LR 也算不出来。

**㊵ 双盲跑与信号验收（Diogenes + Diagnostic Accuracy）**：
- **独立盲跑 N=3**：每次 run 互相隔离、不许看前一次结果（防锚定）；跑完算 source overlap，**<50% 来源重叠 → 标"问题可能问得太模糊"**，回去改问题而不是加 run。
- **信号好坏验收**：LR+ = Se/(1-Sp)，LR- = (1-Se)/Sp；LR+ 5-10 中等有用、>10 强证据、<0.1 强排除。两人评审一致性用 Kappa：<0.20 差 / 0.41-0.60 中等 / 0.81-1.00 几乎完美。
- **代价不对称 cutoff**：假阴性代价是假阳性 5 倍时，不能用 Youden 最优点，阈值往"宁可误报"方向挪。
- **EEOC 4/5ths rule**：分组录取率 / 最高组录取率 < 0.80 = 显著差异影响，必须触发缓解（重训/人工审核/限制用例）。

**㊶ 样本量与多重比较防线**：
- **EPV ≥ 10**（每变量 10 个事件）是回归模型稳定的最低线；做预测模型需 Riley 准则（三条公式同时满足）。
- **Rule of three**：要把"灾难性失败率"上限压到 ≤1%，需要 ~300 个干净样本且零失败——"我们没出过事"的统计学真相。
- **CI 半宽思维**：n ≈ (1.96·σ/δ)²，δ 是你能接受的误差半宽；不是"找 N 个用户"，是"你想把估计精度压到多窄"。
- **多重比较校正**：看 m 个指标时 Bonferroni 把 α 除以 m（5%/20 = 0.25% 才叫显著）；**Fixed-sequence 层级检验**：主指标没过，次级指标直接不许看（防止"主指标输了跑去看留存/客服找补"）。
- **中期止损（O'Brien-Fleming spending）**：早期中期边界极严（前 20% 信息时几乎不可能提前成功），末期才放松——防止"早停占运气便宜"；跑一半算 Conditional Power，低于阈值就提前止损，不凭感觉。

**㊷ 军事情报 tradecraft（OODA + ACH + PHIA）**：
- **OODA + Schwerpunkt**：决策循环要比对手快；选唯一的 Schwerpunkt（决定性打击点）集中兵力，不要平均分。Clausewitz 摩擦：计划预算加 30% 缓冲；三类不确定性里"被误认为已知"最危险。
- **ACH 最少不一致判决**：不数"几条证据支持哪个假设"，而是找"与每个假设不一致的证据最少"的那个；Key Assumptions 分三桶（已验证/待验证/危险假设），每象限配 3 个 signpost。
- **PHIA 概率词硬钉**：remote <10% / unlikely 20-35% / likely 55-75% / almost certain >95%——报告里禁止用"可能/大概/也许"而不钉数字。
- **反欺骗四招**：MOM（Most-likely vs Outlier）/ POP（Proof-of-Process）/ MOSES（Mirroring）/ EVE（Einstellung 反直觉检查）。
- **observed/inferred/unverified 三分离**：情报报告里每条信息必须标注是直接观察到、推断出来、还是未验证的传闻；不允许混着写。

**㊸ 博弈论与多步推演**：
- **重复次数硬分类**：一次性博弈按纳什均衡；有限次重复按逆推归纳；无限次重复才能靠"以牙还牙"维持合作——决策前先确认博弈类型。
- **Mutual Lock 诊断**：双方都不愿先动（先动者吃亏）= 死锁，需要外部事件或第三方破局，不是再开会能解决的。
- **决策单元四角色**：Identify 真正的决策者（不是签字的人）/ Veto（能否决的人）/ Influencer（影响的人）/ Implementer（执行的人）——四角色映射清楚才知道对谁游说。
- **多步推演**：象棋候选着 + Zugzwang 检测（动一步必输就别动）+ 5 维位置评估（Optionality 最常被跳过）；war-table 至少推 10+ 步，每步写"对手最优回应"。
- **对立 mandate 双 generator**：让两个团队分别生成"做"和"不做"的最强论据，再合成；风险循环到两轮空转（新发现的风险和上轮重复）才停。
- **单败淘汰锦标赛**：多个候选方案两两 PK，赢者晋级，最后留下的是最强的——比"投票选最优"更能暴露弱点。

**㊾ EV 决策树纪律**：
- **Choice node vs Chance node 显式分离**：每个分支概率和必须 =100%；选 EV 最高的，但**必须同时报最坏情景和 R:R**，不能只报一个 EV 数。
- **What-flips-it 是交付物的脊梁**：必须写出"哪个概率/价值变到多少，选择会反转"，不能只给一个 EV 数。
- **Ruin check**：只要某分支有小概率、不可恢复的毁灭损失，一次性决策不能用 EV——要用 risk-of-ruin 或风险厌恶效用，EV 在单次决策里是范畴错误。
- **概率必须有出处**：chance node 上每个概率要写来源（base rate / 实测 / 假设），猜的概率要在节点上标红；nonsense 数字乘出来还是 nonsense。
- **显式承认局限**：EV 模型假设风险中性（不反映损失厌恶），小数据变化会大幅翻转结论——它的价值是"逼你把所有分支想全"，不是"科学证明"。

**㊿ 框架证据分级元警示**：
- **ACH 在随机对照实验里只提高信心、不提高准确率**（Otzipka & Volbert 2025；Dhami et al. 2019, N=50 情报分析师）——所以经典竞争假设矩阵不能当证据。
- **证据分级 X 档 = 被对照实验证伪**（不是没人测过）；**机构采用率不能当效果证据**（咨询圈流行 ≠ 有效）。
- **更好的替代是 process tracing**：对每个候选假设做 necessity/sufficiency 逐条测试，而不是数"几条证据不一致"。
- **对自己武器库的怀疑**：遇到著名思维模型（含本文件列的），先问"有没有 RCT 证据？没有的话我是在用它当思维拐杖还是当证据？"

**59 Cost-Benefit 双 NPV（HM Treasury Green Book 血统）**：
- **两条 NPV 分开算**：经济 NPV（含外部性）vs 财务 NPV（只看真实现金流）；四种组合判决：都正=可商业做；经济正财务负=需补贴；**经济负财务正=在毁灭社会价值赚自己的钱，别做**；都负=不做。
- **折现率分档**：政府 4.5% 实值、私人 10%、混合按资本加权、公益 0%；UK Green Book 用 kinked 社会时间偏好率：0-30 年 3.5%、31-75 年 3.0%、76-125 年 2.5%、126-200 年 2.0%、200+ 年 1.5%。
- **乐观偏误 + 税收扭曲成本**：政府项目 capex 加乐观偏误（SOC 阶段 24-44%、OBC 12-24%、FBC 3-10%，有风险登记册可减 30-50%）；税收融资成本强制加 20% METB。
- **BCR 价值分档**：<1 差 / 1-1.5 低 / 1.5-2 中 / 2-4 高 / >4 极高；最低 DSCR 1.2x（低于则债结构撑不住）。

**60 路线图与节奏（Planning Cadence）**：
- **Snowflake Big Boulders**：年度只定 6-10 个高层"大石头"，所有 team plan 必须 map 回来。
- **Basecamp/HEY 6 周硬顶**：每个 feature 2 人（1 程序+1 设计），最多 6 周必须 ship；到点砍 scope。
- **Perplexity 75% Weekly Goals**：每人每周只定 1 个 top priority，完成 75% 就算成功——不要定 5 件事每件做一半。
- **Notion 变分辨率**：本季度列详细项目+roadmap 排序；下季度只写高层 bullet——不要用同样 detail 规划未来。
- **Rolling 12 months / 6 个月一刷**（Spotify）：每 6 个月做未来 12 个月的 plan，前 6 月高信心，后 6 月低信心。

**61 ADR 决策留痕（Architecture Decision Record）**：
- **七段式模板**：Status（Provisional/Accepted/Superseded/Deprecated）→ Context → Decision → Alternatives Considered → Consequences（Positive/Negative 分开列）→ Trade-offs（一句话说清牺牲了什么换什么）。
- **MUST DO**：必须显式评估 trade-off、必须计划 failure modes、必须考虑 operational complexity。
- **MUST NOT DO**：禁止 over-engineer for hypothetical scale、禁止不评估 alternatives 就选技术。
- 技术选型/架构决策/不可逆业务选择都要写 ADR——让未来的人不重蹈覆辙，也让"为什么选 PostgreSQL 而不是 MongoDB"可追溯。

**62 高风险决策角色归属（SPADE/RAPID/Eigenquestion）**：
- **SPADE** = Setting（背景）/ People（谁参与）/ Alternatives（列全）/ Decide（单人拍板）/ Explain（事后沟通）——用单一 Decision-Maker 替代 consensus 拉锯。
- **RAPID** = Recommend / Agree / Perform / Input / Decide 五个角色，每个决策必须明确谁是 D。
- **Kombucha Scale（Square 内部）**：用重要性 × 紧急性两轴判断这个决策值不值得上正式框架；低×低直接拍，高×高才上 SPADE。
- **Eigenquestion**：找出那个"回答了它，其他子问题自动有答案"的母问题。
- **Single Decisive Reason**：必须能用一条独立成立的理由 justify 决策；列不出一条 = 理由集合太弱，不要做。
- **90 天可逆性分界**：90 天内能反转的决策快速做；不能反转的才走完整框架。

**63 双层决策记忆（Decision-logger）**：
- **双层架构**：Layer 1 = raw transcripts（90 天保留，绝不自动加载）；Layer 2 = approved decisions（append-only，每次会议自动加载）。Agent 只读 Layer 2，杜绝把旧辩论当新共识。
- **Decision 记录字段**：Decision / Context / Owner / Deadline / Review Date / Confidence（High/Med/Low）/ Rationale / **Rejected Alternatives [DO_NOT_RESURFACE]** / Action Items / Supersedes / Superseded by。
- **冲突检测三型**：(a) 新提案与已否决提案文本相似度 >70% 自动 BLOCK；(b) 同 tag 下新旧结论矛盾 → 必须 supersede 或 merge；(c) 同一 action 分配给不同 owner → 强制对齐。
- **Reopen 规则**：被 DO_NOT_RESURFACE 标记的提案，只有 founder 显式说"reopen [topic] from [date]"才能重启，agent 无权覆盖。

**64 复合危机 war room（级联推演）**：
- **触发门槛**：单一风险 probability >15% 且 impact >20% ARR，或两个以上威胁可能同时发生。
- **变量上限 = 3 个**：超过 3 个就是分析瘫痪不是洞察。每个变量写清 What changes / Probability / Timeline / Detection signal / First-order impact。
- **三档严重度**：Base（1/3 变量命中）= 可应对；Stress（2/3 命中）= 需要 pivot + board 介入；Severe（3/3 全中）= 存在性危机，需紧急董事会。
- **五种死亡螺旋模板**：Revenue-to-Runway / Key Person 级联 / Market Squeeze / Trust 级联 / Fundraise-Burn——每种都给明确中断点。
- **早期信号阈值示例**：Sponsor >3 周不回复 = 升级；Usage 月跌 >25% = CS 介入；Term sheet <3 份且已谈 60 天 = 并行找 bridge。

**65 公司健康 8 维红绿灯**：
- **8 维**：Financial / Revenue / Product / Engineering / People / Operational / Security / Market，每维 1-10 分，Green 7-10 / Yellow 4-6 / Red 1-3。
- **关键红绿灯阈值**：Runway >18 / 9-18 / <9 月；NRR >110% / 100-110% / <100%；NPS >40 / 20-40 / <20；Deploy freq Daily / Weekly / Monthly；Change failure <5% / 5-15% / >15%；Tech debt <20% / 20-35% / >35%；Regrettable attrition <10% / 10-20% / >20%；Decision cycle time <48h / 48h-1w / >1w。
- **阶段权重**：Seed 期 Product 25% + Financial 20%；Series C 期 People 15% + Operational 15% + Security 10%。Seed 公司 6 个月 runway 正常，Series C 公司 6 个月 runway = 危机。
- 红灯 30 天内必须处理。

**76 工程版 Build vs Buy**：
- **TCO 必须算 3 年**，buy 侧除了 license 还要算：集成成本、升级/breaking change 维护、vendor 不能定制的机会成本、**退出成本（数据迁移 + API 解耦 + 替换工期）**。
- 决策矩阵：战略重要性高 + 有竞争优势 = **build**；战略低 + commodity = **buy**；时间紧 + 团队产能低 = buy（短期）但要写迁移计划；**"never outsource your moat"**——差异化能力一律自建。
- **预设再评估触发器**：vendor 涨价 >30%、团队扩到能自建、vendor 被收购——任一触发即重新评估。
- 即使 buy，也要在外面包一层抽象接口，让未来替换不用重写。

**78 病毒增长工程（K-factor + 回路 + 网络效应）**：
- **K = i × c**，i=人均邀请数，c=邀请→激活转化率（必须按**激活用户**算，按 signups 算 K 会虚高 50-70%）。**K<1 时用户天花板 = N₀/(1-K)**：1000 起始用户、K=0.9 → 约 1 万封顶。**K 必须跨 5 个 wave 测稳定性**：wave1=1.2 但 wave3=0.5 = 有界天花板，不是指数增长。**病毒周期 t 比 K 更值钱**：K=1.2/t=7d 远优于 K=1.5/t=60d。
- **5 类回路**：邀请型（Slack/Dropbox）、协作型（Figma/Notion）、UGC 公开型（Pinterest/Canva）、嵌入型（Typeform/Calendly）、口碑型。**按渠道拆 K**：K_email、K_link、K_content、K_embed 分别算加总。**9 步回路漏斗**：活跃用户→到达分享触发→发起分享→完成分享→被邀请者收到→查看→注册→激活→成为分享者，最大流失步就是优化点。
- **网络效应 cold-start**：先打**原子网络**（Slack 约 3 人/团队、Zoom 2 人、marketplace 一个 zip code），不要大爆炸上线。**硬边优先**：卖家/创作者/司机这些少数派才是瓶颈——先为他们造工具和经济模型，easy side 会自己来。**Flintstone 原则**：早期创始人手动补空边（前 100 单自己履约），但绝不造假用户/假评论。

**79 Cohort 留存地板与 Activation**：
- **留存地板（retention floor）阈值**：月度流失降到 **1-2% 以下**就算触底，之后就是稳定基线。**4 种 cohort 切法**：time-based / channel-based / behavioral（按首个动作）/ revenue-tier。**关键诊断**：新 cohort 的同期（如 M3）留存比老 cohort 高还是低？高=获客质量在改善，低=在恶化。
- **三段式激活**：Setup Moment（"我能用"）→ Aha Moment（"这有价值"）→ Habit Moment（"这是我工作流的一部分"）。**Shaun Clowes 原则：80% 资源投 activation**——activation 没达标前不要投获客（漏桶）也不要投留存。
- **找 aha moment 的数据方法**：列 5-15 个早期动作假设，按"做了 vs 没做"分组，比 D30/D60/D90 留存差，lift 最大的就是 aha——必须再跑实验验证因果（不能只靠相关）。
- **Activation 率 benchmark**：B2B SaaS 横向 15-25%、纵向 20-30%、Dev Tools 10-18%、协作工具 15-22%、分析工具 8-15%；Top quartile 是中位数的 1.5-2 倍。TTV 要同时看中位数和 P90——P90 用户是流失高危。

**80 客户健康分与续费时间线**：
- **健康分四维权重**：产品使用 30-40%、参与度 20-25%、增长信号 15-20%、支持健康 15-20%、财务 5-10%。档位：85+ Thriving / 70-84 Healthy / 50-69 Neutral / 30-49 At-Risk / <30 Critical。**churn 高权重信号**：champion 离职（Critical）、用量下滑 >30%（High）、负 NPS 0-6 分（High）。
- **系统级靶心**：健康分准确率 >70%、领先指标相关性 >0.6、干预成功率 >40%、风险→行动检测窗口 <14 天、误报率 <20%。**At-Risk ARR 占比应 <15%**。
- **续费启动时间线**：Enterprise 180/120/60 天；Mid-Market 120/90/45；SMB 90/60/30；Self-Serve 60/30/14。**分 segment GRR/NRR 靶心**：Enterprise GRR 95%+/NRR 115-130%；Mid-Market 90%+/105-115%；SMB 85%+/100-105%。折扣率应 <10%（卓越 <5%）。
- **Churn 4 档风险分**：Low 0-25 / Medium 26-50 / High 51-75（2 周内定向干预）/ Critical 76-100（48 小时内高接触拯救）。**按 LTV-at-risk / 干预成本比排优先级**——Critical 档高 LTV 客户排最前。

**81 C 端订阅全链路**：
- **全链路 benchmark**：试用开始率 >20%、试用转付费 25-40%（强）、M1 续费 >70%、M6 续费 >50%、月流失 <5%（优 <2%）、dunning 恢复 >30%、win-back 5-15%。
- **非自愿流失占全部流失的 20-40%**——dunning 是被严重低估的收入杠杆。**dunning 时间表**：Day 0 静默重试 → Day 3 第二次 → Day 7 第三次+应用内 banner → Day 10 push → Day 14 宽限期结束暂停 → Day 15 最后召回。**iOS 宽限期 6 天（可配到 16）、Android 3 天**——拉满宽限期每一天都多救回用户。
- **Win-back offer 阶梯**：第 1 周"想你了"→ 第 3 周 30% off → 第 6 周 3 个月 50% off → 第 12 周归档。
- **付费墙漏斗 benchmark**：App打开→付费墙展示 60-95%；展示→CTA 点击 25-45%；CTA→购买确认 70-90%；试用→付费 25-60%。**A/B 样本量底线**：基线转化率 5% 时每组约需 6000 用户才能检测 10% lift。

**83 AI 防幻觉工程**：
- **6 种防幻觉模式按成本/延迟选**：引用强制（1-3 次 LM 调用）、faithfulness 验证（2-6 次）、self-check（2-6 次）、cross-check BestOfN（N 次调用，高风险用）、confidence gating（1 次调用，低延迟）、cheap verifier（1 贵+1-3 便宜）。
- **引用覆盖率阈值**：至少 50% 句子必须带引用；faithfulness 验证 threshold=1.0（必须完全忠实）用于 RAG 问答。**置信度 <0.7 自动转人工审核**——不要给用户看低置信度输出。
- **验证用便宜模型**：把 verifier 换成 mini/haiku 级别，验证成本降 5-10 倍而准确率损失极小。
- **什么时候不用防幻觉**：创意任务（brainstorm/写小说）幻觉是 feature；简单直接抽取加引用是浪费。

**84 AI Eval 铁律**：
- **铁律顺序：error analysis → scorer**——先读 100 条真实 trace 分类失败模式，再写 scorer，不许先写 judge。
- **code check 优先于 LLM judge**：Equals/Contains/Regex/JSONSchema 能机械判断的绝不用 LLM judge。**每个 judge 只管一个失败模式，binary pass/fail**——"质量 1-10 分"的 holistic judge 给不了可行动结论。
- **judge 上线前必须对人标签校准 TPR/TNR**（不是 accuracy）——accuracy 在不平衡数据集上会骗人。
- **RAG 要分别评 retrieval 和 generation**：ContextPrecision/ContextRecall 弱了就去改 retriever，Hallucination 弱了才改 generation。**Iron Law：没有 baseline 不许下结论**——每次 eval 必须报 metric name、样本量、p<0.05、effect size。
- **Agent trajectory 4 维评估**：Effectiveness 40%、Efficiency 20%、Robustness 20%、Safety 20%——Safety 零容忍。**ML 实验不能只看离线指标**——离线 AUC 涨了但线上业务指标没动就不上。

**85 报表质量红旗（Forensic Accounting）**：
- **FCF Conversion Rate = FCF / Net Income，质量企业应 >80%**；持续 <80% = earnings quality 红灯。**SBC >5% of revenue = 真实稀释**，GAAP NI 没反映——看 FCF 时必须把 SBC 加回后的"调整后 FCF margin"和 GAAP FCF 并列。
- **Capex 连续多年 < D&A = 投资不足信号**（在吃老本，不是真轻资产）。**AR 增长 2×+ 于 revenue = 激进收入确认 / channel stuffing**。
- **Goodwill >30% of total assets 且无清晰并购逻辑 = 减值炸弹**。**Guidance 从数字退到方向性语言 = 重大信心信号**，比 guide-down 早 1-2 个季度。**Going concern 披露 = 立即红旗**。
- **Bear Case Strength Score 0-10 加权**：估值拉伸 0-2、基本面恶化 0-2、会计红旗 0-2、竞争威胁 0-2、管理层 0-1、催化剂 0-1；**>6.1 = avoid/short candidate**。

**86 跨行业 metric swap + 财务 DD**：
- **银行**：忽略 EV/EBITDA、Altman Z、current ratio；看 efficiency ratio <60%、HTM 浮亏 >25% tangible equity = 警告。
- **保险**：combined ratio <100% = 承保盈利；**反复 adverse reserve development = 重大红旗**；忽略 premium growth 作为质量信号。
- **REIT**：AFFO payout <85% 有空间涨分红，>100% 是举债分红；忽略 GAAP P/E（折旧扭曲）。
- **Biotech**：runway <6 季度 = 即将融资；Phase 1→approval ~8-10%、Phase 2 ~15%、Phase 3 ~50-60%、filed ~90%——风险调整 pipeline 价值。
- **Buy-side DD 7 条 red flag**：客户集中度 >30%、毛利率无原因下滑、**EBITDA-to-cash conversion <70%**、审计师带强调事项段、关联交易非 arm's length、激进收入确认、debtor days 无原因上升。

**89 财务模型稳健性**：
- **结论翻转测试**：关键假设变动 ±15% 就翻转结论 = **coin flip，不是 recommendation**。
- 永远给 base / upside / downside 三档，标注哪几个 driver 区分它们。**事实 vs 预测必须分开标签**。Precision without accuracy is noise——别在粗估上给 4 位小数。
- **15 财报触发器→切入角度**：Margin Pressure（收入平/升但 operating margin 降 → 卖"效率/降本"）、Cash Depletion（储备缩水+burn 上升 → 卖"capital efficiency"）、S&M Explosion（S&M 增速 > revenue → 卖 conversion 改进）、Inventory Build-up（inventory 增速 > revenue → 卖 demand planning）。
- **Fund waterfall 4 段**：return of capital → 8% preferred return → GP catch-up → 80/20 split。**Carry 标准 20% above 8% hurdle**。**83(b) election 必须在 grant 后 30 天内提交**。Exercise window standard 90 days，employee-friendly 5-10 年。

**90 商标与版权 IP**：
- **4 个必跑搜索流**：USPTO TESS/TSDR + CIPO + 普通法/web/州注册 + WIPO Madrid Monitor。只查联邦局 = 漏掉普通法 senior user。**Nice 分类配对**：Tech SaaS = Class 9（软件）+ Class 42（SaaS）；法律科技 SaaS 必须加 **Class 45（法律服务）**。
- **Hit-volume 熔断**：任一 wildcard 查询 >50 hits 时，只跑 exact-match + phonetic。**混淆测试**：美国 DuPont 13 因素（knockout 只看前 4：标记近似/商品相关/贸易渠道/驰名度）。
- **EU 版权 Cofemel 两步测试**：(1) 是否构成"作品"；(2) 是否体现作者"自己的智力创造"。两步都过才有版权。**AI 生成物红线**：纯算法/随机生成的输出不体现作者智力选择 = 无版权；只有当作者在 prompt、参数、筛选、编排上留下"free and creative choices"痕迹时才可能受保护。

**95 决策可逆性与机会成本**：
- **Type 1（单向门）**：反转成本"六个月重构 + 两个破裂的合作关系"——慢下来、广泛咨询、事前写死"好"的标准。**Type 2（双向门）**：低成本可回退——快速决定、设 review point、不许占用 Type 1 的时间预算。
- **Misclassification 四种伪装**：网络效应、沉没成本心理、技术锁定、关系损害——名义上的双向门实际是单向门，必须显式点名。
- **机会成本 = 下一个最好的单一替代选项的价值**——不是所有替代选项的平均，也不是总和；必须是"如果当前选项被排除，你会选哪个"。"这事不花钱所以可以做"是经济文盲——机会成本常是主导成本。
- **强制扩展 option set**：不要在被给的两个选项里选；主动问"还有什么第三、第四种做法"。**默认选项（status quo）经常是桌上最理性的那个**——因为它的信息最充分、downside 已知。

**97 阈值设定与元认知**：
- **No gap → threshold doesn't exist → oracle doesn't ship**：如果有害样本和有益样本在分数上不分离，就没有阈值能选；不要硬上。
- **Grade 必须配 baseline**：表里要写 accuracy、baseline、per-class counts。**Silent failure 是最大敌人**：oracle 版本一变、阈值 quietly 漂移、出问题时无法归因——必须每次调用都 log score + threshold + model version。
- **知识四层 hierarchy**：Recognition（认得）→ Explanation（能用自己话讲给新手）→ Application（能在新场景准确用）→ Generation（能主动识别哪里该用）。大部分人停在 Recognition 却以为到了 Application。
- **三个监控探针**：Explanation probe（不查资料讲机制，哪里含糊就是幻觉）/ Prediction probe（对新案例做出"具体到能被证伪"的预测）/ Contradiction probe（什么证据会推翻你现在的理解？答不出 = 不可证伪 = 没在干活）。
- **Miller 7±2 chunks**：工作记忆同时只能 hold 约 7 个组块。**Sweller 三类 load**：Intrinsic（不可减只能 chunk）/ Extraneous（呈现方式造成的负担，必须消灭）/ Germane（构建新图式的有效努力，要保护）。

**98 12 陪审员红队与失败模式库**：
- **法庭结构**：1 个 prosecutor（论证 idea 会失败）+ 1 个 defense（论证会成功）+ **12 个陪审员**（不同背景、互相看不见、独立投票）+ 1 个 judge（写裁决和"什么条件会翻转判决"）。**Clerk 铁律**：你（操作 agent）永远不辩、不投票、不软化判决。
- **7 种常见失败模式库**：(1) 低估依赖（别的系统/流程/人/文化必须先变）；(2) 利益相关方对齐太晚才发现；(3) 压力下 scope 膨胀（原约束被放弃，结果样样平庸样样不精）；(4) 交接点执行失败；(5) 前提条件失效；(6) 资源 attrition（关键人/预算/注意力在到达自持续前流失）；(7) 反馈回路缺失。
- **Stated vs Operative values**：把每个价值观翻译成行为定义（"我们重视创新" → "我们资助可能失败的实验，且不因深思熟虑的赌注没赢而惩罚人"）。两个价值观拉扯时，结果揭示的是真实排序，不是声明排序。
- **Trust audit 四驱动**：能力/动机/一致性/透明 四类信号分维度打分，先找出最受损的那一个；修复规则：在最受损维度上做一个"single specific act"——泛泛的道歉无效；但如果损害信号持续出现，修复动作会被抵消（"no signal — the erosion cancels the repair"）。

**99 Outside View / Planning Fallacy / 过度自信校准**：
- **时间估计硬修正**：软件项目默认 ×1.3-1.5（Microsoft +30-50%）；大坝类工程 ×3-8（Dam builder ×3 起步）；"90% 确信能在 deadline 完成"的人，实际只有 ~60% 按时；**90% CI 应在 90% 时间覆盖真值**——连续几次覆盖失败即模型无效。
- **100% 确信时 ~1/5 是错的**（Fischhoff 1977）；医生 88% 确信肺炎时实际准确率 ~20%（Christensen-Szalanski 1981）；1/3 新创业者"绝对确信"会赢，4 年内 2/3 失败。
- **Kahneman-Klein 有效性测试**：高有效性环境（规律可重复+快速反馈）直觉才可信；低有效性环境（历史无规律、反馈延迟）必须用 outside view。
- **"likely" ≈ 65-80%**；首选 50% 和 80% CI；**LR 强度**：弱 1.5-3× / 中 3-10× / 强 10-100× / 定论 100×+。

**100 Loss Aversion / Choice Architecture / Fogg B=MAP**：
- **损失约为等额收益痛苦的 ~2-2.25 倍**（Tversky-Kahneman）；默认选项参与率 70-90%（养老金 enrollment）；"jam study"：6 个选项 outsell 24 个——**选项甜点 3-5 个**，>7 个触发 choice paralysis。
- **Fogg B=MAP**：Behavior = Motivation × Ability × Prompt；低动机高能力靠 prompt、高动机低能力靠 friction reduction；**工作记忆 ~4 个 chunks**（Cowan，不是 Miller 7±2）。
- **37% rule optimal stopping**（Christian/Griffiths）：面试/选房时，前 37% 只看不选，之后第一个超过前面最好的就定。
- **暗模式法律红线**：Omnibus 30 天最低价规则；UK drip pricing 2025-04-06 生效；California ARL 2025-07-01；EU CRD art.22 预勾选可退款——"违法"和"讨厌"是两回事，12 个违法模式对照表必查。

**101 Lollapalooza / Munger 逆向 / 能力圈**：
- **逆向必须列 3-5 个失败模式**；安全边际测试："如果分析错 30%，还成立吗？"
- **Lollapalooza 评分**：🟢 0-2（正常）/ 🟡 3-5（24h 冷却，尾部概率 +5pp）/ 🟠 6-9（72h 冷却）/ 🔴 ≥10（反向操作）——3+ 独立偏误同向 = caution，4+ = red alert。
- **能力圈 gate**：历史判断准确率 ≥70% 才算在圈内；跨学科 ≥3 门含 1 硬科学；共振 ≥3 独立票 +1 置信度，回声 −1。
- **H/M/L 严重性**：>净资产 20% 或 >5 年 = H；1-20% 或 1-5 年 = M；<1% 或 <1 年 = L。

**102 Premortem 基准失败率表**：
- **软件项目 70% 超期、45% 预算超 100%+；创业 5 年存活 50%；产品发布 70-95% 失败；错聘 18 月内辞退 40-50%；M&A 70-90% 价值毁灭；45% 功能部署后无人用；build→distribution 失败 ~80%；OSS CLI <100 star 占 95%**——做任何项目前先查这张表，不要假设自己是例外。
- **Prospective hindsight 比普通风险评估多暴露 ~30% 风险**（Klein）；生成 8-15 个失败模式跨 7 类；Top 3-6 风险各配早期信号+缓解；**1 个 High×High 胜过 10 个 Low×Low**。
- **过去时失败框**："假设已失败 6 个月，为什么？"；4-9 个 genuine failure modes，每个 2-3 段 <300 词， grounded in plan details。
- **P×I 1-25**：1-4 low/5-9 med/10-14 high/15-25 critical；review cadence 周/双周/月/季。

**103 反馈干预的反效果**：
- **~40% 反馈干预反而降低绩效**（Kluger & DeNisi 1996 meta）——反馈不是免费的好东西。攻击任务/下一个具体步骤，不攻击人格；窄标准（shape perception）vs 全球标准（intelligence）对比。
- **6 种反馈误导**：probabilistic / incomplete / hidden / ambiguous / absent / biased；**缺席反馈 ≠ 正面反馈**——绿灯/通过信号很少真正证明你以为它证明的东西。
- **Brier score 校准循环**：追踪 stated confidence vs actual hit rate；过度自信类偏差要求追踪 ≥10 次预测。
- **Blame the task, not the person**：自评不确定时怪信息环境而非自己能力，去 enrich 而非内省。

**104 多模型辩论 / Devil's Advocate / 选项概率带**：
- **Round 1 blinded 独立作答防锚定**；8 轮收敛上限；过早收敛时强制 devil's advocate 一轮；**加更多模型只加回声不加视角**。
- **Verdict 阈值**：FAIL = 任一 Critical 无短期缓解或 3+ Major；PASS WITH CONDITIONS = Critical 有缓解或 1-2 Major；PASS = 无 Critical/Major。3 攻击向量：Logical Soundness / Edge Case / Structural Integrity。
- **5 个选项概率带**：Conventional p>40% / Mainstream 20-40% / Uncommon 10-20% / Unconventional 5-10% / Wild card <5%；至少 1 个来自 bottom 两带。
- **架构决策心算 10× 和 100× 当前负载**；Steel-man 先行。

**106 历史类比纪律**：
- **Thucydides Trap**：过去 500 年 16 次 power transition 中 **12 次以战争告终**；**王朝周期 200-300 年**一轮（Turchin）；金融危机跨 800 年 66 国共享同一组特征（Reinhart-Rogoff）。
- **强制 3-5 个平行史**，每个显式标注 structural match（actor 配置/权力分布/制度环境相似）vs 类比失效点；**反模式 #1：cherry-pick 单类比当预测**。
- **诊断问题必须先答**：精英 aspirants 与 positions 的 ratio 是否在上升？财政能力相对需求是否在下降？答不出 = 模式不适用。
- **Neustadt & May 偏差表**：Availability bias（Vietnam syndrome 约束美国干预一代人）+ Generational forgetting（1929/2008 教训随亲历者退休 fade）。

**107 博弈论形式化工具**：
- **Nash 存在定理**：每个有限博弈至少 1 个纳什均衡（可能混合策略）；Strictly dominant 直接打无需进一步分析。
- **Hawk-Dove**：若 V<C（打斗代价>战利品），混合 ESS = **p*=V/C**（Hawk 占比）；Stag Hunt 风险主导吸引盆 > 收益主导——演化偏好"安全"而非"最优"。
- **Vickrey 二价密封**：truthful bidding 占优；**一价密封 IPV：b(v)=v(n-1)/n**（竞标者越多 shade 越少）。
- **Bayesian persuasion concavification**：检察官案例——先验 P=0.3、法官定罪阈值 0.5，最优是无辜时 3/7 产"罪证"、4/7 产"无罪"，总定罪概率从 0 拉到 **60%**。
- **Rubinstein 交替出价**：δ→1（耐心足够）→ 分成趋近 **50-50**；耐心即权力。

**127 用户研究样本量与 JTBD**：
- **JTBD 4 forces**：Push（现状压力）+ Pull（新方案吸引）vs Anxiety（切换焦虑）+ Habit（现状惯性）；**Go/no-go：Push+Pull > Anxiety+Habit by margin，否则不建**。Evidence confidence：strong 3+ sources / moderate 2 / directional 1 / hypothesis 0。
- **Sample sizes**：contextual interview 5-8/segment、usability 5/flow、survey 100-500+、diary 10-20、card sort 20-30；**Nielsen：5 users 找 ~85% 可用性问题 per flow**。
- **SUS benchmark**：**68 = 平均、72 = 好（top 30%）、85 = 优秀（top 10%）**；task success 平均 78%。
- **Validation interview Go 标准**：≥3/5 当前 workaround + 能说出近期后果 + 愿推荐；**前 20 分钟必须 problem-only**；目标 90% yes rate from non-paying。
- **定性传统样本**：phenomenology 5-25、IPA 3-6、grounded theory 20-30、case study 2-4；饱和 = 连续 2 个 interview 无新 code。
- **Sean Ellis PMF 阈值 >40%**（"very disappointed if product went away"）。

**128 A/B 进阶与因果推断**：
- **Cohen's d 阈值**：small 0.2 / medium 0.5 / large 0.8；α=0.05、power=0.80；**O'Brien-Fleming alpha spending function** 做 interim look（250/500/750 users）；SPRT bounds 早停。
- **Sample size**：1% baseline → ~150k/variant for 10% lift、~43k for 20% lift、~7.7k for 50% lift。
- **DEFF = 1+(m-1)·ICC**；20% dropout → enroll 25% more；Monte Carlo ≥1000 simulations（5000-10000 for stable 80% power）。
- **Propensity matching**：caliper **0.1 SD**；balance after matching **SMD<0.1**；DiD 检查 parallel trends。
- **Effect size benchmarks**：η² 0.01/0.06/0.14、r 0.10/0.30/0.50、Cramér's V 0.07/0.21/0.35；VIF<1.5；R̂<1.01、ESS>1000。
- **P-hacking 红旗**：p=0.049 with 95% CI barely excluding zero → suspect；5 类 bias：confounding/selection/collider/measurement/reverse causation。

**129 创业验证 Playbook**：
- **Problem-solution fit**：Pain severity = frequency（daily/weekly/monthly/quarterly）× intensity（1-5）；10-15 problem interviews；MVP scope 4-12 周；Go 阈值：**>70% problem validation + >60% feature hit rate + <14 天到 first validation**。
- **2-week validation**：Day 1-3 problem interviews（target 10）、Day 4-7 landing page/waitlist、Day 8-12 concierge MVP（2-3 paying customers）、Day 13-14 go/pivot/stop；**pre-set success criteria before Day 1，mid-playbook 不许改**。
- **Research-driven planning**：failure confidence **<3%** 才放行；5 pre-mortem iterations × 8 agents；**Byzantine 2/3（5/7）agreement** on risk severity；≥3 sources per major decision；research confidence ≥70%；时间投入 6-11h（20-30% 总项目）。
- **Optimism buffer**：timeline +30-50%；senior hire 3-6 月 fill、onboarding 2-3 月 productive。

**130 事故 Postmortem 纪律**：
- **Exactly 3 concrete corrective changes**（no more, no fewer）；root causes 1-2 per issue；每个 change 必须有 owner + due date。
- **Severity P1-P4**；**P1 postmortem 48-72 小时内**；5 Whys for major issue；SLO 阈值触发 incident。
- **Pre-mortem**：6 月后视角；4-9 genuine failure modes；每段 2-3 段 <300 词 grounded in plan details；输出 3-5 checklist items + 3-sentence summary。
- **Blameless**：blame the system not the person；action item 禁语"improve monitoring/better testing"。

**131 库存与 EOQ**：
- **EOQ = √(2DS/H)**；holding cost 通常 = unit cost × **25% annual rate**。
- **Safety stock**：Z=1.28（90% service）/ **1.65（95%）** / 2.33（99%）；SS = Z × σ_demand × √Lead Time（单变量）或 Z×√(LT×σ_d² + d_avg²×σ_LT²)（双变量）。
- **ABC 分类**：A=10-20% SKUs / 70-80% value（tight control）；B=20-30%/15-20%；C=50-70%/5-10%。**XYZ by CV**：X=0-0.5（statistical forecast）、Y=0.5-1.0、Z=>1.0（manual）。
- **ROP = (Avg Daily Demand × LT) + Safety Stock**；Dead stock 阈值：>90/180/365 天无动销；excess：A 类 >90 天供应。
- **Forecast tracking signal = CFE/MAD**，阈值 ±4。

**132 TOC 五步法与 DBR**：
- **Five Focusing Steps**：Identify → Exploit → Subordinate → Elevate → Repeat（防 inertia）。
- **Throughput per Constraint Unit (T/CU) = (Price − TVC) / Constraint Time**——product mix 按 T/CU 排序，不是 margin。
- **DBR buffer penetration**：0-33% Green（正常）/ 34-66% Yellow（monitor）/ 67-100% Red（expedite）；constraint buffer = Production LT × Safety Factor 1.0-2.0。
- **Little's Law：Lead Time = WIP / Throughput**；**Takt Time = Available Time / Customer Demand**，任何步超 takt = 潜在 bottleneck。
- **Critical Chain**：Project Buffer = **50% of critical chain task safety time aggregated**；feeding buffers at non-critical chain feeding points。

**133 精益与 SPC**：
- **OEE = Availability × Performance × Quality**；**World-class：OEE ≥85%、Availability >90%、Performance >95%、Quality >99.9%**；Six Big Losses。
- **Cp/Cpk**：<0.67 very poor、1.0-1.33 marginal、≥1.33 good、≥2.0 excellent；**Cpk=1.0 → 1,350 PPM、1.33 → 32 PPM、1.67 → 0.3 PPM、2.0 → 0.001 PPM**。
- **FMEA RPN = Severity × Occurrence × Detection**（各 1-10）；AIAG-VDA Action Priority（High/Med/Low）替代纯 RPN。
- **SPC control limits ±3σ**；Western Electric rules：9 points one side、6 trending up/down、14 alternating。
- **SMED**：separate internal（machine stopped）vs external（machine running）setup；target **single-minute ≤10 min exchange**。
- **Cost of Quality**：poor performer **15-20% of sales**、world-class **2-5%**。

**134 多准则决策（AHP/TOPSIS/EVM/Decision Tree）**：
- **AHP**：Saaty pairwise scale 1-9（equal/moderate/strong/very strong/extreme）；**Consistency Ratio CR < 0.10**；max 7-9 criteria per level（cognitive limit）。
- **TOPSIS**：closeness coefficient = D⁻/(D⁺+D⁻)，rank by highest。
- **EVM**：**SPI=EV/PV、CPI=EV/AC**；EAC=BAC/CPI（typical）；**TCPI=(BAC-EV)/(BAC-AC)**；Critical Ratio = SPI×CPI。
- **Decision Tree**：folding back right-to-left；**EVPI = EV(with perfect info) − EV(without info)**。
- **Sprint velocity**：last 3 sprints average；commitment band ±10%；capacity focus factor 0.6-0.8。

**135 公共政策与项目评估**：
- **Logic model**：Inputs → Activities → Outputs → Outcomes → Impact；评估类型 Formative（改进）/ Summative（判断有效性）/ Developmental（emergent）。
- **Cost-effectiveness ratio = Cost per Unit of Outcome**（如 cost per life saved）；attribution 需 counterfactual comparison group。
- **因果识别工具箱**：RCT gold standard / **DiD parallel trends 假设** / RDD treatment threshold local linear / IV；样本量按 effect size + α=0.05 + power=0.8 算。
- **Policy brief 结构**：Problem → Evidence → Options → Recommendation；stakeholder map by interest × influence；implementation barriers feasibility/cost/political acceptability。

**136 OKR 与 Decision Journal**：
- **OKR**：每 level **3-5 objectives**（cognitive bandwidth）；**stretch target 70% attainment = success**（不是 100%）；weekly/bi-weekly check-in（>6/quarter）；alignment >90%。
- **KR 必须可量化**："Increase NPS from 45 to 60"（start → target），不是"improve NPS"。
- **Decision Journal**：pre-commitment 记录 decision + expected outcome + confidence level；post-mortem 对照；calibration tracking stated confidence vs actual hit rate；systematic bias identification（overconfidence/confirmation）。

**137 引用四要素强制 + 跨章可追溯**：
- 每个关键数字必须凑齐四要素：**机构名 + 文件名 + 发布时间 + 可访问定位（页码/章节/URL）**，凑不齐的标 `[待核]`，不能用 [1][2] 糊弄。
- 跨章节引用同一个数字，不能重新编号；第二次引用时写"见 [3]"而非重复列来源。
- 文末参考资料节，每条引用必须能独立打开/查到，不能只写"某某研报"无标题无日期。
- 上一版报告已核实的数字在新版不能写"上一版已核实、不重复检索"，必须在脚注保留一行可追溯摘要（数字+来源+日期），否则新版作为独立报告时证据链断裂。

**138 口径三问（市场规模必问）**：
- **定义**：这个数字包含什么、不包含什么？广义/中义/狭义三层，必须选一层并写清边界。
- **样本**：统计口径（出货量/营收/装机量、全球/中国、自然年/财年、用户去重还是不去重、月活还是日活）。
- **增速**：+X% 是同比还是环比？基数是哪年？季度年化还是全年？
- 多个来源数字打架，**先查是否口径不同**（如"微短剧"vs"AI 剧"vs"漫剧"是否同一口径），口径一致仍打架才并列双方口径并说明取舍。

**139 TAM/SAM/SOM 下钻到"谁付钱+单位经济全链"**：
- TAM 不能停在行业大盘数，必须下钻公式：目标客户数 × 渗透率 × 客单价，每个变量写来源。
- SAM 必须算全链单位经济：**CAC（获客成本）、COGS（交付成本）、退款率、毛利率、LTV/CAC 比值**。
- SOM 必须算：3 个月验证预算上限、最大可承受亏损、客单价提升路径（年费/陪跑/SKU 扩展）。
- "头部 X% 客户付费意愿强"是**假设不是事实**，必须用 ≥5 个客户访谈或预售 Landing Page 验证；没验证前写成"待验证假设"，不能当论据。

**140 竞品矩阵六维（不能只列两个直接对手）**：
- 必须覆盖 5 类玩家：**平台自带工具 / 开源免费（Dify/Coze 类）/ 垂直专家 / MCN 自研 / 代运营服务商**。
- 每维打分：价格 / 深度 / 交付方式 / 客户案例 / 获客渠道 / 护城河。
- "平台不会做垂直"是核心反驳，**必须找平台产品策略证据**（最近 3 个月发布/招聘 JD/财报电话会议），不能凭感觉。

**141 FMEA 评分锚定（不拍脑袋）**：
- **S（严重度）1-10**：1=客户吐槽、3=客户流失、5=营收下滑 10%、8=公司罚款/重大事故、10=公司倒闭/合规处罚。
- **O（发生度）1-10**：1=十年一遇、3=五年一次、5=每年一次、8=每月一次、10=每周发生。
- **D（可探测度）1-10**：1=自动监控必发现、3=周报发现、5=季度审计发现、8=客户投诉才知道、10=事后才发现。
- RPN = S×O×D；**>200 必须有缓解计划，>400 必须消除（不能接受）**。
- 每个评分必须写锚定理由（如"S=8 因为政策处罚直接停业务"），不能只写数字。

**142 红队/多模型辩论必须挂外部证据**：
- 红队不能是内部头脑风暴，**每个反方论点必须挂一个外部证据**（客户访谈记录 / 竞品拆解截图 / 预售 Landing Page 数据 / 行业公开数据）。
- 3 个反方各至少 1 个外部证据，没有证据的反方论点作废（写"直觉怀疑，待验证"）。
- 辩论结论必须写清楚：**哪个反方被证据击败、哪个反方仍然成立（必须缓解）**。

**143 执行计划工作量校正 + 渠道可行性先验**：
- 估算工作量 **×1.5-2x**（Parkinson's Law + 沟通成本 + 需求变更）。
- 渠道可行性先验证：找 10 个客户之前，先确认渠道真的能触达他们（社群活跃度 / 邮件送达率 / 冷启动回复率 benchmark）。
- 在 95% 客户亏损的市场里，找 10 个愿意反馈的客户比预期难 2-3 倍——把"找客户"本身当作一个需要验证的假设，不是执行动作。

**144 Kill Criteria 必须加成本上限（不只看指标）**：
- 除客户数/续费率/转化率外，必须加：**3 个月验证总投入上限（¥X）、CAC 上限（¥Y）、最大可承受亏损（¥Z）**。
- 钱花到上限即使指标没到也停，不能因为"再等等就好"继续烧——这是沉没成本陷阱。
- 外部触发型 Kill（如"平台出免费工具"）必须配**监测指标和预警频率**（如"每周搜一次平台产品更新"），不能只写触发条件。

**145 Decision Journal Brier 校准**：
- 每条预测记录五要素：**陈述 + 信心% + 依据 + 可观测指标 + 截止日期**。
- 到期后：命中=1、未命中=0；**Brier score = mean((confidence - outcome)^2)**。
- 理想 Brier=0（50% 信心 = 50% 命中）；**>0.25 说明校准差（过度自信或不够自信）**。
- 每 10 条预测做一次校准回顾，识别是 overconfidence 还是 underconfidence，下一轮调整信心区间。

**146 证据未到齐不能给 GO——执行摘要与正文口径必须一致**：
- 经营/创业类任务，**核心地基数据（当前入住率/ADR/渠道占比/竞品真实成交价/客户访谈记录）未到位时，只能给 CONDITIONAL GO，不能给 GO**。
- 执行摘要写"GO 信心 X%"，正文就不能写"数据到手前不写代码"——这是自相矛盾。要么执行摘要写 CONDITIONAL GO（条件：48h 数据到位），要么数据真的到了再写 GO。
- 判决三档：GO（证据 L3+，已付费验证）/ CONDITIONAL GO（证据 L2，差 1-2 个关键数据）/ NO-GO（证据 L1 或反证）。数据是"待委托方提供/假设"的，一律降到 CONDITIONAL GO。

**147 评分工具必须先声明是"排序"还是"阈值"，不能混用**：
- Pain Score / RICE / WSJF / 五视角评分等工具，开场必须写清：这个分数是用来**排序候选路径**，还是用来**卡 Go/No-Go 阈值**。
- 如果是排序工具，就不能写"Pain >70 才做"；如果是阈值工具，所有候选路径都必须过这个阈值才能进 P1。
- 最常见错误：写一个阈值，然后选了一个低于阈值的 P1（因为它"可执行"）。这等于告诉读者阈值是摆设。
- 修正方式二选一：①阈值改为"得分 >X 且解决方案成立"；②明确写"本分数只排序，不做阈值；P1 选 56 分是因为它可执行成本最低，另一个 63 分方案后做，是因为解决方案被外部条件（合作方当前不具备落地条件）否决"。

**148 单位经济必须有统一模型，保守/天花板数字可互相校验**：
- 所有收入项必须走同一个公式：**年收益 = 月均增量 × 分润率 × 12**，不能一个地方写 1500/月、另一个地方写 6 万/年（1500×12=1.8 万≠6 万）。
- 分润模型必须写清 5 件事：①实施费（一次性还是月费，多少）②分润基数（房费/毛利/净利，扣不扣渠道佣金）③分润率 ④结算周期 ⑤退款/坏账处理。
- 保守/中性/天花板三档必须列在一张假设表里，让读者能复算：月增量 = 现有基数 × 提升幅度 × 转化率。
- 任何"X%→Y%"的提升假设（如复购率 5%→15%）必须有依据（行业 benchmark / 历史 A/B / 竞品案例），不能凭空拍。

**149 跨行业类比必须声明可比性条件，不能用 A 行业失败率否定 B 行业**：
- "AI 短剧 95% 亏损，所以文旅代运营也别做"是**跨行业类比滥用**——不同市场、不同客户、不同成本结构，失败率不可迁移。
- 跨行业类比的合法用法：①明确写出两个行业的相似条件（都是重资产/都是投流驱动/都是平台抽成）②也写出差异条件（客户不同/交付周期不同/获客渠道不同）③结论是"参考"不是"决定"。
- 否定一个方向的理由，必须基于**本行业自己的事实**（文旅代运营获客成本高、交付非标、分润结算难），不能套别的行业的失败率。

**150 合作类项目必须前置书面框架（MOU/数据授权/账号归属）**：
- 基于合作方资产（客户/资源方/合作伙伴）做内容、做系统、拿分润的项目，**没书面 MOU 之前不写代码、不做内容、不投入人力**。
- MOU 至少一页纸，写清 6 件事：①数据授权范围（哪些经营数据可以用）②账号归属（小红书/抖音/企微账号注册在谁名下）③分润比例与结算周期 ④排他条款（期限/范围/补偿）⑤退出机制（停做后账号/内容/数据归谁）⑥保密条款。
- 现实风险：技术方基于合作方资产做内容涨粉后，合作方随时可以换人、不认分润、拿走账号——这是最大前置风险，比任何市场风险都大。
- "无书面主体"这一硬前置，不能在后续版本迭代中丢失。

**151 Kill Criteria 必须用相对 baseline 的提升，不能拍脑袋绝对值**：
- 没有 baseline 的止损数字（如"单条咨询 <5 条换方向"）是拍脑袋——如果历史 baseline 是单条 20 条咨询，<5 是暴跌；如果 baseline 是 2 条，<5 是暴涨。
- 启动任何 P1/P2 之前，先记录 baseline：现有粉丝数、历史笔记平均咨询率、加微率、下单率、内容生产成本。
- Kill Criteria 改成相对值："3 个月后单条咨询率 < baseline × 0.5 = 停"或"提升 < baseline × 1.2 = 换方向"。
- 外部触发型 Kill（如"平台出免费工具"）必须配监测频率（每周搜一次/每月看一次平台更新）。

**152 验证漏斗必须多级递进，不能一步跳**：
- 手动验证（发邮件/冷启动/预售 Landing Page）不能"≥2 回复就投 MVP"——回复可能只是礼貌回复，不等于成单意向。
- 标准验证漏斗 4 级：①触达（发 50-100 封邮件/帖子）→ ②回复率（≥10% 才继续）→ ③明确需求沟通（≥2 个进入需求讨论）→ ④书面意向（≥1 个要报价/要预算确认）。
- 每一级都有淘汰率：触达→回复 10-20%，回复→需求沟通 30-50%，需求沟通→书面意向 20-30%。
- 只有走完 4 级才投 MVP；中途任何一级不达标就停，不要因为"有人回邮件"误判为"市场成立"。

**153 图表数值标签精度纪律（标签失真=图在说谎）**：
- 柱顶/数据标签**禁止硬编码 0 位小数**；按整组最大值统一精度：max<10 保留 2 位、10–100 保留 1 位、≥100 保留 0 位，尾零自动去除（1.20→1.2）。
- 反面案例：传 [1.2,1.5,1.9,2.3]（万亿元口径）却用 `:,.0f`，四个标签变成 1/2/2/2，不同数值显示成一样，图表在掩盖差异。
- 同一张图精度必须统一（由整组最大值决定，不能每个点各用一套格式）；金额量级 <10（万亿/千亿折算、占比、比率）场景必查小数位。

**154 坐标轴与顶点标签余量纪律（防裁切/防重叠）**：
- 雷达/极坐标/折线/柱状图的 r 轴或 y 轴上限必须留 **15–20% 余量**，不能贴满边界（`set_ylim(0,5)` 会把边界标签裁掉）。
- 满分/最大值附近的数据标签少外偏（避免顶到外围轴名）；标签与轴名、相邻标签重叠时按角度自适应偏移。
- 出图后必查：边界顶点数值是否完整显示、标签是否压轴名、是否有标签飞出坐标区；被裁的关键判断项（如五力 5 分）比缺一张图更糟。

**155 财务结论必须用概率加权期望值，不能把单情景收益当预期回报**：
- 每个候选路径要分情景给：成功概率 p × 该情景收益 = 期望收益；失败情景计入损失，禁止只列乐观/基准/悲观的情景值就当结论。
- 报告开头的"信心 X%"必须能映射到概率口径（如信心 60% 对应成功概率区间），并写清这个概率依据什么；不能信心值和财务模型各说各话。
- 反面案例："合计 24 万/9 万"是情景值，没乘成功概率；MICE 起量、内容起量、复购提升各自成败概率不同，应分别加权再汇总期望净利。
- 期望值为负或临界的路径，即使天花板收益很高，也按 CONDITIONAL/NO-GO 处理；不要用天花板情景撑 GO。

**156 成本与现金流必须做成完整模板，不能只列分润/销售收入**：
- 收入侧之外，成本侧至少列全：①人力（开发/陪跑/客服的人天 × 日费率）②工具订阅与算力 ③实施交付人天 ④差旅 ⑤渠道佣金/平台抽成 ⑥退款与坏账 ⑦税费与支付通道 ⑧维护更新与多平台运营。
- 统一利润口径：**毛利 = 收入 − 变动成本（交付/渠道/抽成/退款）；净利 = 毛利 − 固定成本（人力/工具/维护）− CAC − 税费**；再单独算回本周期与现金跑道月数。只有分润收入、没有成本和现金流的表不是利润模型。
- 人力成本不能漏：实施费、陪跑、内容生产、客服常被低估；按人天 × 费率写入模型，不写"顺手做"。
- 纸面赚钱但现金为负会破产：利润是会计概念，现金才是现实；必须单独列"到首笔收入时间"和"最大可承受亏损"。

**157 关键经营假设必须配敏感性表，单点假设不可信**：
- 对最影响结论的 3–5 个假设做区间测算：客户数/转化率/客单价/复购率/平台抽成/入住率，按基准 ±30%（抽成可分 20%/30%/50% 三档）列出对应净利与是否仍 Viable。
- 标出最敏感变量：哪个假设偏离一点结论就反转；该变量就是最先要验证的赌注（呼应 Value/Usability/Viability/Feasibility 四分类）。
- 反面案例：维护成本、客户数、客单价全是拍的单点；未看"客户数 −50% 或抽成升到 50% 时模型是否还成立"。

**158 付费意愿必须前置一手验证；上架/试用后用漏斗区分"没流量"还是"没需求"**：
- 二手市场数据强 ≠ 目标客户愿付钱；开发前先做 3 个意向金/定金或 5 个深访，拿到书面付费意向再投入开发（L4 闸门，见武器 104/152）。
- 上线后必须配完整漏斗：曝光 → 点击 → 试用/激活 → 付费，并设最小曝光量；下载 ≠ 活跃 ≠ 付费。
- Kill 前先查曝光基数：0 付费可能是根本没拿到流量，不是没需求；曝光不足时先补流量/渠道，不能直接判定需求不成立。反过来，有足量曝光仍零付费，才是需求问题。

**159 Kill 与验证必须有统计功效；外部风险配监测指标、频率与触发阈值**：
- 判定成败前定义最小样本量与基准率；10 封邮件、2 个回复这种小样本不足以判成败（礼貌回复 ≠ 意向，样本太小易误杀也易误放）。扩大到有统计意义的分层名单，再按漏斗各级基准率判。
- 外部触发型风险（平台出免费工具、政策收紧、开源模板更新）不只列风险名，要配：监测指标（平台工具覆盖题材数/政策细则/开源更新频率）、监测频率、达到什么阈值触发 Kill 或转向。
- DEFER（暂缓）的方向必须写明"满足什么条件重新评估"（本地化成本降到多少、渠道门槛达到什么水平、出现什么合作切口），不能一缓了之。

**160 知识产权与合规条款必须单独成节，不能并进 MOU 一句话带过**：
- 内容/模板类产品先划版权边界：拆解竞品剧本结构、分镜、台词、prompt 是否落入侵权范围；AI 生成物的可版权性、客户肖像/素材授权、AI 生成内容标注义务逐项核对（见主线 90 商标与版权 IP）。
- 评估可复制性：模板包/方案容易被同行或平台复制时，护城河在哪（行业 know-how、客户关系、数据壁垒、持续迭代）；纯模板易复制要在风险里写明。
- 合作类除武器 150 的 MOU 六项外，补：内容/素材版权归属、肖像与隐私授权、平台规则（AI 内容限流/审核）、退出后作品与账号处置；政策要求全流程人工审核时，工具/产品价值会下降，要重估。

**161 每笔收益必须反推所需客户/单量并对照渠道现实，冲突即收益表不可信**：
- 每个年收益数字反推到底盘：所需客户数 = 年收益 ÷ 客单价（或所需团数 = 年分润 ÷ 每团分润），再拆成转化率倒推所需触达量；把这个底盘和已知渠道现实对照。
- 反推结果与现实冲突时（如年收益需 30–75 团，但已知 MICE 难接到企业单），该收益档不可信，必须下调或标注为天花板假设，不能把不现实的团数写进保守档。
- 复购率、转化率类提升（如 5%→15%）必须给当前 baseline、客人池/订单量、触达打开率，并做档位敏感性；无依据的提升幅度不进保守/基准档。

**162 财务测算必须走端到端主线，不能只给收入或只给单位经济**：
- 标准链路（详见 `references/financial-model.md`）：市场容量下钻 → 收入桥 → 成本分类 → 单位经济 → 简化利润表 → 现金流跑道 → 盈亏平衡 → 回本/ROI → 敏感性与期望值 → 竞品对标。
- 单位经济不成立（单笔生意亏钱）时，后面的总量、利润、估值都不用算，直接标红旗；成本侧没列全时，收入再高也只是流水不是利润。
- 概览版可只给毛利结构一句话；紧凑/深度版必须按链路走到回本与现金流，不能停在"收入示例"。

**163 收入必须走收入桥逐层拆解，不能直接给一个年收入数字**：
- 年收入 = 付费客户数 × 客单价 × 复购/续费次数；付费客户数 = 触达量 × 试用转化率 × 付费转化率。每一层转化率都要写假设与来源，缺依据标 `[待核]`。
- 订阅模式用 ARR = 客户数 × 年客单价，净增 = 新签 + 扩购 − 流失 − 降级；不能把签约额当当期收入。
- 禁止跳过漏斗直接给"服务 100 个客户、年收入 X 万"；客户数必须能从触达和转化率反推出来。

**164 成本必须五类分类并算清毛利层级，人力成本不得漏项**：
- 成本归入：COGS（交付直接成本）/ 变动成本（渠道抽成、退款坏账、支付通道）/ 固定成本（人力、工具算力、房租、维护）/ 获客成本 CAC / 期间费用。
- 利润层级：毛利 = 收入 − COGS；贡献利润 = 毛利 − 变动成本 − CAC；净利 = 贡献利润 − 固定成本 − 税费。逐层可复算。
- 人力按人天 × 日费率计入；实施、陪跑、客服、内容生产、多平台运营不得写成"顺手做"的零成本（武器 156）。

**165 必须算盈亏平衡点并对照 SOM 现实，超出可触达范围即模型不成立**：
- 保本客户数 = 固定成本 / 单位贡献毛利；保本销量、保本客单价同理反推；Break-even ROAS = 1 / 贡献利润率。
- 算出平衡点后必须对照 SOM：保本所需客户数/单量在可触达渠道范围内吗？超出即单位经济在现实规模下不成立，不能靠"以后放量"掩盖。

**166 现金流与跑道必须单列，纸面盈利不等于活得下去**：
- 月度净现金 = 当月现金收入 − 当月现金支出（含人力、采购、投放、税费、还款）；现金跑道 = 期初现金 / 月净烧钱；单列到首笔收入时间。
- B 端/项目制账期长，要算垫资占用；跑道 <6 个月且无明确下一轮 path = Deal Breaker 红旗。
- 利润是会计概念、现金才是现实：毛利为正但经营现金持续为负，按现金陷阱处理。

**167 先判商业模式再套财务口径，五类模式不可混用**：
- 先归类：订阅 SaaS / 硬件销售 / 服务交付 / 交易抽成 / 内容广告；各类收入确认方式、成本大头、毛利基准、核心指标不同（口径表见 `financial-model.md` 第二节）。
- 收入确认不能混：订阅按期分摊、硬件按出货、服务按里程碑/工时、平台按 GMV×抽成、广告按曝光/成交；把 GMV 当收入、把签约额当收入是常见错误。
- 分行业毛利/获客/回本预警线查 `references/indicators.md`，不用本处经验基准替代最新行业数据。

**⑦ 每节末尾固定出 Flags**：每个主要章节结束后必须有红/黄旗小节——红旗是"可能杀死项目"的问题（市场太小/巨头有网络效应/监管禁止/单位经济算不过来），黄旗是"需要验证或缓解"的顾虑（获客贵/创始人无领域经验/需改变用户习惯/同质化）。没有风险也要写"本节无显著红旗"，不能省略——省略会让用户以为你漏看了。

**增强模块（按需嵌入）**

| 增强模块 | 嵌入位置 |
|---------|---------|
| Fermi 封底测算（自下而上+自上而下交叉） | 市场规模章 |
| 行业周期属性（顺/弱/抗周期 + 产能周期位置） | 市场规模章 |
| SCP（结构—行为—绩效，含集中度阈值） | 竞争格局章 |
| SWOT（SO/WO/ST/WT 四策略） | 格局/战略章 |
| 护城河五类型与宽窄评级 | 竞争格局章 |
| 商业模式四维（客户/生产/渠道/盈利+壁垒） | 竞争格局章 |
| BCG 波士顿矩阵 | 产业链价值章 |
| 产业三步法（行业调查→供应方→进入壁垒六要素） | 产业链价值章 |
| 估值四法（市场法/DCF/VC法/成本法 + 乘数纪律） | 风险与建议章；**仅投资判断场景用，小团队创业/业务进入直接跳过** |

### Step 4 · 生成可视化图表（深度版）

麦肯锡风格配色（勃艮第红 `#7A1F2B`），复用 `scripts/generate_report_template.py`：

| 图表 | 用途 |
|---|---|
| 柱状+折线双轴 | 市场规模与增速 |
| 环形图 | 市场份额分布 |
| 雷达图 | 五力评分 |
| 水平条形 | 产业链利润池 |
| 堆叠柱状 | 细分结构演变 |
| 面积/折线 | 价格与趋势 |
| 半对数折线 | 成本/效率下降曲线 |
| 四象限气泡 | BCG 赛道定位 |

> 概览版不强制出图；决策版图表数量按篇幅档弹性（紧凑版 ≥4 图即可），但每张图必须标数据来源。中文字体须显式设置 Noto Sans CJK / 系统可用中文字体，禁止中文乱码方块。
> 调用图表函数前先查 `references/script-api.md` 的签名表与数据形状；入参长度/类型/越界会被中文校验拦截。`add_chart` / `add_source` 的来源文字不要再自带“来源：”前缀，函数会自动补“数据来源：”。

### Step 5 · 成稿与交付前自检

深度版用 python-docx 生成（参考脚本工具函数）；概览版直接输出 Markdown。**交付前必须过 `references/framework.md` 末尾的交叉验证 checklist 与本文件自检清单**，不合格先返工再交付。

## 二、分析方法论核心原则

1. **判断先行**：每节先一句话亮判断，再用证据支撑，结尾回扣主线。
2. **三级数据分级**：一级（财报/官方统计/协会）直接陈述；二级（券商/机构/专家）显名归因；三级（媒体/自媒体/行研报告）仅作线索并标"待复核"。
3. **结论强度匹配证据**：已证实→"核心驱动是 X"；合理推断→"多源印证指向 X"；单一来源→"一种可能是 X，亦可能 Y/Z"，不把单一来源写成定论。
4. **口径透明**：规模数据必须写明统计口径（出货量/营收/装机量、全球/中国、自然年/财年）；口径冲突时**先查是否口径不同**（广义/中义/狭义三层），口径一致仍打架才并列双方口径并说明取舍。
5. **反面证据并列**：给乐观判断时同步写出对照面（风险、替代、失败先例），防锚定。
6. **数字可溯源**：关键数字逐个联网核实；"去年/近期"改为具体年月；不把归属不明的事件安到具体主体。

### 反幻觉硬规则（三档通用，逐条对照执行）

| 规则 | 必须做到 | 禁止 |
|---|---|---|
| 数字 | 必有引用或测算公式；找不到源就在正文标 `[待核]` 并继续 | 写"约数千亿""市场很大"却无来源 |
| 政策 | 必带**文号 + 发文日期 + 链接**（如"发改高技〔2024〕XXX号，2024-XX-XX"） | 只写"国家鼓励 XX 产业"这种空话 |
| 排名/市占率 | 必带**年份 + 统计机构**（如"2024年 IDC 数据，CR3=62%"） | 用"行业领先者""头部企业"代替具体名次 |
| 公司案例 | 必有出处（年报/招股书/权威报道） | 凭印象写"听说某公司做得很好" |
| 国外对标 | 必须实际检索过海外数据 | 想当然写"美国应该也是这个趋势" |
| 趋势词 | 用"过去 3 年 CAGR = X%"这种带数的说法 | 写"快速增长""蓬勃发展""前景广阔" |

### 语言纪律（禁止 AI 腔，三档通用）

以下表达在最终判决、建议段、执行摘要中**绝对禁止出现**，包括变体与近义表达——这些是 AI 软话，不是决策：

- ❌"有潜力""前景广阔""市场空间大""想法不错""方向可以""未来可期""大有可为"
- ❌"可以尝试""可以试试""不妨先做""建议先做 MVP""先做市场调研""可以先试水"
- ❌"整体来说还是有机会的""如果……就能……""只要……就有可能……"
- ❌任何"先肯定 + 但是 + 风险"的三段式开头
- ❌任何用赞美、共情、关心作为开场的开头（"这个想法很有趣""你研究得很深入"）

**替代表达**：直接给立场——"建议启动 / 有条件启动 / 暂缓 / 不建议启动"，紧跟证据；信息不足时直接说"你还没证明 X（举具体是哪条证据）"，不要用"虽然……但是……"软化。

### `[待核]` 标记机制（不阻塞流程，但绝不编造）

- 找不到可靠来源的数字，**不要卡住整篇、更不要编一个看起来合理的数**：正文该位置标 `[待核]`，继续往下写。
- **单板块 `[待核]` 占比 > 30% → 退回重搜**（说明这个板块检索深度不够，不能带病交付）。
- 禁止用"约 / 大约 / 据估计 / 据推测"这类模糊词伪装成已核实——要么有来源，要么明明白白标 `[待核]`。
- 文末"口径说明与待核实数据"小节统一列出所有 `[待核]` 项，附上"建议下一步去哪取这个数"。

### 引用编号规范（深度版强制）

- 正文关键数字后用上标编号标注，如"2024 年市场规模 1234 亿元 [3]"；
- 文末设"参考资料"节，按编号列：`[N] 机构名《报告标题》, 年份, 可访问定位（页码/章节）, URL`；
- 一条引用必须凑齐"机构 + 文件 + 时间 + 可访问定位"四要素，凑不齐的归入 `[待核]`。

## 三、交付标准（按档位）

| 项 | 概览扫描版 | 深度决策版（默认） | 可行性紧凑版 |
|---|---|---|---|
| 篇幅 | 3–6 千字 | 约 1–1.5 万字（按主题弹性） | 6–9 千字 |
| 图表 | 0–2 表，可选简表 | ≥5 图、≥5 表 | ≥4 图、对比表+单位经济表 |
| 结构 | 10 节扫描模板 | 八大模块+增强模块 | 约束→模式打分→单位经济→路线→止损 |
| 必备结论 | 阶段判断 + TOP 机会/风险 | 推荐路径 + 淘汰项 + 风险边界 | 明确做什么、不做什么、回本与止损线 |
| 数据来源 | 信源清单 | 每个关键数字标注级别与出处 | 同左，待核实项单列 |

## 四、交付前自检清单（任一不通过先返工）

**档位裁剪**：标注【概览】为概览扫描版必查项（轻量任务只过这组即可，不被深度项拖慢）；标注【深度】为深度决策版/紧凑版额外必查项；未标注为三档通用。

**事实与信源（三档通用）**
- [ ] 关键数字是否来自一级/二级来源；三级来源是否已标"待复核"
- [ ] 是否命中软文指纹（通稿句式、数字无出处、多站雷同、时间矛盾）；命中是否降级或丢弃留痕
- [ ] 单一来源结论是否已标"待验证"，矛盾口径是否**先查广/中/狭口径差异**而非强行取舍
- [ ] 规模数据口径是否写明（地域/币种/统计口径/年份）
- [ ] 政策是否带了文号+发文日期+链接；排名/市占率是否带了年份+统计机构
- [ ] 是否还残留"快速增长/蓬勃发展/前景广阔"等无数据趋势词；有无"约/大约/据估计"伪装成已核实
- [ ] 每个 `[待核]` 是否已在文末统一列出；单板块 `[待核]` 占比是否 ≤30%（超了要补搜）

**框架与逻辑**
- [ ] 【概览】行业阶段判断、TOP3 机会与风险是否给出，而非只罗列框架名词
- [ ] 是否避免"政策说要做→所以市场增长→所以能赚钱"的无机制跳跃（须补规则—玩家—传导链）
- [ ] 【深度】市场规模是否给了 TAM/SAM/SOM 三层口径 + 三情景表（每情景写了假设），而非单一线性外推一个增速
- [ ] 【深度】竞争格局、市场规模两板块是否先给提纲经用户确认再写正文
- [ ] 【深度】每个"安全/有优势"的判断是否过管道化三问：有无议价权、利润被谁拿走、客户能否轻易替换
- [ ] 【深度】价值链是否拆到 ≥5 个环节并标注毛利率/议价权，而非只写"某环节赚钱"
- [ ] 【深度】推荐结论是否同时给出淘汰项与理由；定位是否具体到客户/问题/方式（换成竞品仍成立=不锐利，须重写）

**决策收敛（经营/创业类必查，投研概览版可跳过）**
- [ ] 融资条款/组合仓位对冲/组织 HR/工程 SRE/合规风险工程/垂直领域等延伸武器的对应自检项，见 `references/extended-weapons.md`「对应自检条目」一节；常规行业调研任务不查。
- [ ] 出判决前是否先过了 L1-L4 证据成熟度闸门；零付费证据（L4 未达）时有没有越权直接给 GO
- [ ] 结论段、执行摘要有没有出现"有潜力/前景广阔/可以试试/不妨先做"等 AI 腔禁止词
- [ ] 是否给了明确四档判决（GO/有条件GO/暂缓/NO-GO）而非"建议综合考虑"，GO 时整体信心是否≥70%
- [ ] 有没有踩中合理化借口黑名单（"市场很大""只要1%""先发优势""做出来用户自然来"），踩中是否戳破
- [ ] 五视角（市场/财务/运营/战略/风险）是否各打了 H/M/L 并按规则矩阵收敛
- [ ] 是否按 Value/Usability/Viability/Feasibility 四类抽了核心假设，低信心×高影响的是否标为最先验证项
- [ ] 痛点是否打了频率×强度分（≥20才做），是否区分了"嘴上说有用"和"真金白银付钱"两种证据
- [ ] 是否说清了"客户为什么要从现有方案切到你"（切换催化剂），说不出就别做；是否找到了 10x 改善点而非 2x 渐进
- [ ] 单位经济是否算了硬公式（LTV=(ARPU×毛利率)/月流失、CAC、回本周期），是否单独算了现金流/跑道（警惕纸面赚钱现金为负）
- [ ] 定价是否锚在客户感知价值与次优替代之间，而非照竞品或成本加成
- [ ] 三情景是否给了概率（乐观20%/基准55%/悲观25%），悲观情景是否联动考虑，是否预置了三级应急预案
- [ ] MVP 是否 4–12 周可交付、每个功能映射到已验证痛点、有没有考虑 Wizard of Oz 人工先行
- [ ] 失败叙事是否具体到数字、触发点、连锁后果，而非"增长不及预期"空话
- [ ] 对标成功案例是否做了归因分解（多少是可复制方法 vs 运气/时机/不可复制禀赋）
- [ ] 是否过了免费替代、Feature-not-a-company、冷启动、平台/AI依赖、时机、规模诚实这些拷问
- [ ] 每个拷问是否都落到"→计划改什么"，而非只批评不改方案
- [ ] Kill criteria 是否带日期和可证伪数字（"第N周还没X→停"）
- [ ] 是否指出了那个"用时间不用钱就能证伪最大假设"的最便宜测试，及其前置门槛
- [ ] 进大额投入/谈判前是否写了 BATNA（谈不成走什么下一步）
- [ ] 每个主要章节末尾是否出了 Red/Yellow Flags（没风险也要写"无"）
- [ ] 是否诚实说明了规模量级（小生意/成长公司/平台级），而非把小生意包装成大故事
- [ ] 动手前是否先判问题类型（Cynefin）：Complex 域是否用了 Probe 小实验而非分析预测
- [ ] 预测时间/预算/成功率时是否用了 Outside View（参考类 base rate 为锚，调整幅度 ≤30%，N<30 不下结论）
- [ ] 重大决策是否写了签字 memo、逐字保留反对者原话、排了 90 天复盘
- [ ] 拍板前是否过了 8 项决策健康分（≥32/24/16/15 分数线），下注是否用 half-Kelly，安全垫是否按稳定/周期/投机留了 30/50/70%
- [ ] 对抗复审时是否给 reviewer 只 artifact 不给结论；≥2 个独立 voice 反对初始立场时是否当真信号处理
- [ ] 红队结论是否标注收敛度（5+ agent 命中=Critical），反论是否击败了 steelman 而非 strawman
- [ ] Pre-mortem 是否按五类原因生成（明显/慢漏/错假设/外部/人事），是否找到了 monkey（最关键假设）而非只列 pedestal
- [ ] 投资/收购/大额投入前是否过了 8 条 Deal Breaker 硬清单（单客户>30%、runway<6 月等）
- [ ] 大额投入（>$25K 或 >12 月）是否跑了 NPV，hurdle rate 是否按稳定/成长/高风险分了 10/20/30%，是否跑了 50% downside
- [ ] 是否用 Sean Ellis 40% "非常失望" + W1→W4 留存 ≥40% 判断 PMF；留存曲线是趋平还是滑向 0（滑向 0 别加投放）
- [ ] 客户访谈是否遵守 Mom Test 三铁律（谈生活不谈 idea、问过去不问未来、说<20%听>80%），是否至少 5-10 人且你被惊讶到
- [ ] 定价是否设计了 Good-Better-Best 三档（Better 50-70% 甜区、中间档是入门档 3-4x），折扣是否按场景分档且不在四种情况打折
- [ ] GTM 模式是否按 ACV 分段（$1-10K PLG / $10-50K sales-assisted / >$50K 全销售）；企业单是否过了 MAP 3 周死单规则和 EB 6 问
- [ ] 销售运营是否对照了 benchmark（5 分钟响应 21x、pipeline 3-5x、销售周期分档、SDR/AE ramp 数字、day-30/60/90 三里程碑）
- [ ] 流失运营是否有 offer-to-reason 映射（不给 50%+ 折扣）、健康分权重、dunning 节奏、用量 80% 触发扩张
- [ ] 定位语句是否过了 Moore 模板 + 6 个月可抄性闸门；>$50K 丢单是否做了 win/loss 访谈；竞品在你 ICP win rate >50% 时是否诊断为 positioning 病而非 sales 问题
- [ ] A/B 测试是否有护栏指标、样本量算好、不 peek；2 周实验循环是否单变量、成功 1 周内 3x 资源
- [ ] 竞品分析是否分了 Observed/Inferred/Implication 三层，是否避免"没观察到=没有"和推测动机，拐点是否要求持续 ≥2 月
- [ ] 董事会沟通是否用了 Three Things 叙事 + 4 层指标层级（指标季度间不换），坏消息是否提前 48-72h 预通报
- [ ] Moat 是否只评已存在的（不评"将积累"），Opportunity 和 Startup Score 是否分开打，是否过了矛盾检测器
- [ ] 流程决策是否过了 Musk 五步（删完没加回 10%=删得不够），管人是否按 TRM 而非头衔，OKR 是否接受 70% 达成算强，可逆决策是否在 70% 信息时就拍
- [ ] 风险登记册是否用 P×I 1-25 分档，是否同时扫了内部 4 维 + 外部 PESTEL 6 维，Act/Watch 是否强制分（不全标"立刻做"）
- [ ] 复杂问题是否画了 Issue Tree（规则 of 3、2 层封顶、叶子可证伪），分类是否单维度 MECE，结论是否金字塔式 2-3 论据
- [ ] 多项目排序是否用了 RICE/WSJF/ICE/MoSCoW 具体刻度（而非拍脑袋），三地平线资源比例是否匹配阶段，是否用 Fixed Appetite 反估时
- [ ] 多假设竞争是否列了 Top 10 + Must-not-miss 清单，每条证据是否挂了带出处的 LR，是否问了"真凶不在 Top10 里"
- [ ] 关键结论是否做了 N=3 独立盲跑，source overlap <50% 是否回去改问题；信号打分器是否算了 LR+/Kappa/4-5ths rule，代价不对称下是否调了 cutoff
- [ ] 样本量是否算了 EPV≥10 / Rule of three / CI 半宽；多指标同时看是否做了 Bonferroni/Fixed-sequence 防摘樱桃；长周期项目是否预设了 O'Brien-Fleming 中期止损线
- [ ] 对抗复审是否用了 OODA/Schwerpunkt，情报报告是否标注 observed/inferred/unverified，概率词是否硬钉数字（remote<10/unlikely 20-35/likely 55-75/almost certain>95），是否过了 MOM/POP/MOSES/EVE 反欺骗
- [ ] 多步推演是否推了 10+ 步每步写对手最优回应，是否检测 Zugzwang，决策单元四角色是否映射清楚，是否用了对立 mandate 双 generator + 单败淘汰锦标赛
- [ ] EV 决策树是否写了 what-flips-it（哪个变量变到多少选择反转），是否做了 ruin check（小概率毁灭损失不能用 EV），概率和是否=100%，每个概率是否标了出处
- [ ] 引用的思维模型是否过了"框架证据分级"——被 RCT 证伪的（如经典 ACH 矩阵）是否不当证据用，机构采用率是否没被当成效果证据
- [ ] 公共政策/大额补贴类项目是否算了双 NPV（经济账 vs 财务账），折现率是否按 kinked 社会时间偏好率（3.5%→1.5%），是否加了 20% METB 和乐观偏误，BCR 是否过了 1.5-2 中、2-4 高的分档
- [ ] 路线图是否用 Fixed Appetite 反估时、Snowflake 6-10 Big Boulders、Basecamp 6 周硬顶、Perplexity 75% weekly goal、Rolling 12 months 变分辨率
- [ ] 不可逆技术/业务选择是否写了 ADR 七段（Status/Context/Decision/Alternatives/Consequences/Trade-offs），是否避免了 over-engineer for hypothetical scale
- [ ] 高风险决策是否明确了 SPADE/RAPID 的 D（谁拍板），是否找了 Eigenquestion 母问题，是否能用 Single Decisive Reason 一条理由 justify，90 天可逆性分界是否遵守
- [ ] 决策记录是否双层（raw 90 天不自动加载 + approved append-only），被否决提案是否标了 DO_NOT_RESURFACE，新提案与旧案相似度 >70% 是否自动 block
- [ ] 复合危机是否用 war room（变量上限 3、Base/Stress/Severe 三档、5 种死亡螺旋命名），早期信号阈值是否量化（Sponsor>3 周/Usage 月跌>25%/Term sheet<3 份谈 60 天）
- [ ] 公司体检是否过了 8 维红绿灯（runway>18/NRR>110%/NPS>40/change failure<5%/tech debt<20%/regrettable attrition<10%/decision cycle<48h），阶段权重是否匹配 Seed/Series C
- [ ] 工程 Build vs Buy 是否算了 3 年 TCO + 退出成本，vendor 涨价>30% 是否已设再评估触发器，差异化能力是否一律自建
- [ ] K-factor 是否按激活用户（非注册）算、跨 5 wave 测稳定、K<1 时算了天花板=N₀/(1-K)；病毒回路是否按渠道拆 K，9 步漏斗最大流失步是否定位；网络效应产品是否先打原子网络+硬边
- [ ] Cohort 留存地板是否降到 1-2% 以下，4 种切法是否用过，新 cohort M3 留存比老 cohort 高还是低；activation 三段式是否分了，80% 资源是否投了 activation，分品类 benchmark 是否对照
- [ ] 客户健康分是否四维权重（产品30-40%/参与20-25%/增长15-20%/支持15-20%/财务5-10%），检测窗<14 天、误报率<20%；churn 4 档风险分是否按 LTV-at-risk 排序；续费时间线是否按 segment（Ent 180/120/60、MM 120/90/45、SMB 90/60/30）
- [ ] C 端订阅全链路 benchmark 是否对照（试用转付费 25-40%、M1 续费>70%、月流失<5%），非自愿流失 20-40% 是否被低估，iOS 宽限 6 天是否拉满，付费墙漏斗逐层 benchmark 是否对照
- [ ] AI 防幻觉是否按 6 模式成本/延迟选、引用覆盖率≥50%、置信度<0.7 转人工、验证用便宜模型省 5-10x；创意任务是否没硬上防幻觉
- [ ] AI eval 是否先 error analysis 再写 scorer、code check 优先于 LLM judge、每个 judge 只管一个失败模式 binary、judge 对人标签校准 TPR/TNR；RAG 是否分 retrieval/generation 诊断；LLM eval 是否报 baseline+effect size；Agent trajectory 4 维权重是否配了 Safety 零容忍；离线涨≠线上涨是否上线
- [ ] 报表质量是否过 FCF Conversion >80%、SBC >5% 收入、AR 增长 2× revenue、Goodwill >30% 资产、Guidance 退化信号；Bear Case 0-10 加权是否 >6.1
- [ ] 跨行业看财报是否用了 metric swap（银行看 efficiency ratio、保险看 combined ratio、REIT 看 AFFO payout、biotech 看 runway<6 季度）；buy-side DD 是否过了 EBITDA-to-cash <70% + 7 条 red flag
- [ ] 财务模型关键假设 ±15% 翻转结论是否当 coin flip 不推荐；15 财报触发器是否对应了切入角度；Fund waterfall 是否 8% hurdle + 20% carry，83(b) 是否 30 天内提交
- [ ] 商标是否跑了 4 搜索流（USPTO+CIPO+普通法+Madrid）、Nice 分类配对（Tech=9+42、法律科技=45）、>50 hits 熔断；EU 版权 Cofemel 两步是否过，AI 生成物是否因无"作者智力选择"而无版权
- [ ] 决策可逆性是否分了 Type 1/Type 2、四种假可逆伪装是否点名；机会成本是否算了 next-best single alternative；是否强制扩展 option set、status quo 是否被当桌上最理性选项
- [ ] 评分系统阈值是否算了 separation table（no gap → threshold doesn't exist）、配了 baseline、log 了 score+threshold+model version 防 silent failure；元认知是否过了 4 层知识 + 3 探针（Explanation/Prediction/Contradiction）；Miller 7±2 + Sweller 三类 load 是否减了 extraneous
- [ ] 重大决策是否上过 12 陪审员独立投票（clerk 不软化判决）；7 种跨行业失败模式是否逐条查了早期预警信号；Stated vs operative values 是否用近期决策反推；Trust audit 四驱动是否找了最受损维度并做 single specific act
- [ ] 时间估计是否做了 outside view 修正（软件 ×1.3-1.5、大坝 ×3-8）；90% CI 是否在 90% 时间覆盖真值；100% 确信时是否记得 ~1/5 是错的
- [ ] 是否量化了 loss aversion ~2x、默认选项 70-90% 参与率；选项甜点 3-5 个（>7 触发 choice paralysis）；Fogg B=MAP 三要素是否齐；工作记忆 4 chunks（不是 7±2）
- [ ] Lollapalooza 评分是否打分（0-2/3-5/6-9/≥10）；能力圈 gate 历史判断准确率 ≥70%；安全边际"分析错 30% 还成立吗"
- [ ] 是否查了基准失败率表（软件 70% 超期/创业 5 年 50% 存活/产品发布 70-95% 失败/M&A 70-90% 价值毁灭）；prospective hindsight 多暴露 ~30% 风险；1 个 High×High 胜过 10 个 Low×Low
- [ ] 反馈干预是否记得 ~40% 反而降绩效（Kluger & DeNisi 1996）；是否攻击任务而非人格；缺席反馈 ≠ 正面反馈
- [ ] 多模型辩论是否 Round 1 blinded 防锚定；8 轮收敛上限；选项 5 个带概率带（Conventional >40%/Mainstream 20-40%/Uncommon 10-20%/Unconventional 5-10%/Wildcard <5%）；Devil's advocate 3 向量攻击
- [ ] 历史类比是否强制 3-5 个平行史并标注 match/break；Thucydides 12/16、王朝周期 200-300 年；cherry-pick 单类比是否被反例
- [ ] 博弈论是否形式化：Nash 存在、Hawk-Dove p*=V/C、Vickrey b(v)=v(n-1)/n、Bayesian persuasion concavification、Rubinstein δ→1 → 50/50
- [ ] 用户研究：JTBD 4 forces Push+Pull > Anxiety+Habit；样本量 contextual 5-8/segment、usability 5/flow；NNG 5 users 找 85%；SUS 68/72/85；Validation ≥3/5 workaround + 前 20 分钟 problem-only；Sean Ellis >40%
- [ ] A/B 进阶：Cohen's d 0.2/0.5/0.8、O'Brien-Fleming alpha spending；1% baseline → 150k/variant for 10% lift；DEFF=1+(m-1)·ICC；Propensity caliper 0.1 SD、SMD<0.1；p=0.049 红旗
- [ ] 创业验证：Pain = frequency × intensity；10-15 interviews；Go >70% validation + >60% feature hit + <14 days；2-week playbook Day 1-3/4-7/8-12/13-14；failure confidence <3%、Byzantine 2/3 (5/7)；timeline +30-50%
- [ ] 事故 postmortem：exactly 3 corrective changes、1-2 root causes、owner+due date；P1 48-72h；pre-mortem 6 月后 4-9 failure modes；P×I 1-25 分档 + review cadence
- [ ] 库存：EOQ=√(2DS/H)、holding 25%/年；Safety stock Z=1.65 (95%)；ABC A=10-20%/70-80% value；XYZ CV 0-0.5/0.5-1.0/>1.0；ROP=DD×LT+SS；tracking signal ±4
- [ ] TOC：五步法 Identify→Exploit→Subordinate→Elevate→Repeat；T/CU=(Price-TVC)/Constraint Time；DBR buffer 0-33/34-66/67-100%；Little's Law LT=WIP/Throughput；Critical Chain buffer=50% task safety
- [ ] 精益 SPC：OEE world-class ≥85%/90%/95%/99.9%；Cpk=1.0→1350 PPM、1.33→32 PPM、1.67→0.3 PPM；FMEA RPN=S×O×D；SPC ±3σ + Western Electric rules；SMED target ≤10 min；COQ poor 15-20% sales、world-class 2-5%
- [ ] 多准则决策：AHP CR<0.10、max 7-9 criteria；TOPSIS closeness=D⁻/(D⁺+D⁻)；EVM SPI/CPI/EAC/TCPI；EVPI=EV(with info)−EV(without)；sprint velocity last 3 sprints、±10% commitment
- [ ] 公共政策：Logic model Inputs→Activities→Outputs→Outcomes→Impact；DiD parallel trends、RDD threshold、RCT gold；Policy brief Problem→Evidence→Options→Recommendation；OKR 3-5 objectives、70% attainment=success、>90% alignment；Decision Journal pre-commit + calibration tracking
- [ ] 引用四要素：每个关键数字凑齐机构+文件+时间+定位；跨章引用不重新编号；上一版数字在新版保留一行可追溯摘要
- [ ] 口径三问：市场规模数字写清定义（含/不含）、样本（出货量/营收/月活/去重）、增速（同比/环比/基数年）；多源数字打架先查口径差异
- [ ] TAM/SAM/SOM 下钻：TAM 写公式+每变量来源；SAM 算全链（CAC/COGS/退款率/毛利率/LTV:CAC）；SOM 算 3 月验证预算+最大可承受亏损；"头部客户付费意愿强"标为待验证假设
- [ ] 竞品矩阵：覆盖 5 类（平台自带/开源免费/垂直专家/MCN自研/代运营）×6 维（价格/深度/交付/案例/渠道/护城河）；"平台不会做垂直"挂产品策略证据
- [ ] FMEA 锚定：S/O/D 每维 1-10 写锚定理由；RPN>200 有缓解、>400 消除；不只写数字
- [ ] 红队挂证据：每个反方论点挂外部证据（客户访谈/竞品截图/预售数据）；无证据反方作废；写清哪个反方被击败、哪个仍成立
- [ ] 执行计划校正：工作量 ×1.5-2x；渠道可行性先验（社群活跃度/冷启动回复率）；找客户本身是待验证假设
- [ ] Kill Criteria 加成本上限：3 月总投入上限、CAC 上限、最大可承受亏损；钱花到上限即使指标没到也停；外部触发型 Kill 配监测频率
- [ ] Decision Journal Brier：每条预测写五要素；到期算 Brier score；>0.25 说明校准差；每 10 条回顾一次 over/under confidence
- [ ] 证据闸门一致性：核心地基数据（入住率/ADR/渠道占比/真实成交价/客户访谈）未到位时只能 CONDITIONAL GO；执行摘要与正文口径不能矛盾（GO vs 数据到手前不写代码）
- [ ] 评分工具定位：Pain Score/RICE/WSJF 等先声明是排序还是阈值；选了低于阈值的 P1 必须解释为什么（可执行成本最低/解决方案被外部条件否决）
- [ ] 单位经济统一模型：年收益=月均增量×分润率×12；写清实施费/分润基数（房费/毛利扣不扣渠道佣金）/结算周期；保守/天花板在一张假设表可复算；X%→Y% 提升有依据
- [ ] 跨行业类比合规：用 A 行业失败率否定 B 行业前，写清相似条件和差异条件；否定理由必须基于本行业自己的事实
- [ ] 合作类 MOU 前置：没书面 MOU 不写代码不做内容；MOU 含数据授权/账号归属/分润比例/排他/退出机制/保密 6 项
- [ ] Kill Criteria 相对 baseline：启动前记录 baseline（粉丝/咨询率/加微率/下单率/成本）；止损用"低于 baseline×0.5"或"提升 <baseline×1.2"，不拍绝对值
- [ ] 验证漏斗 4 级：触达→回复率≥10%→≥2 个需求沟通→≥1 个书面意向；走完 4 级才投 MVP；回复≠成单意向
- [ ] 概率加权期望值：每路径给成功概率×收益算期望净利；情景值≠期望值；信心%映射到概率口径；天花板情景不撑 GO（武器 155）
- [ ] 完整成本模板：人力人天×费率/工具算力/实施/陪跑客服/差旅/渠道佣金抽成/退款坏账/税费/维护/多平台运营列全；算毛利、净利、回本周期与现金跑道（武器 156）
- [ ] 财务主线完整：容量下钻→收入桥→成本分类→单位经济→利润表→现金流跑道→盈亏平衡→回本→敏感性期望值→竞品对标；单位经济不成立不放大总量（武器 162）
- [ ] 收入桥拆解：客户数=触达×试用转化×付费转化；×客单价×复购；逐层假设标来源；订阅用 ARR 不把签约额当当期收入（武器 163）
- [ ] 成本五类分层：COGS/变动/固定/CAC/期间费用；毛利→贡献利润→净利逐层可复算；人力人天计入不漏项（武器 164）
- [ ] 盈亏平衡：保本客户数=固定成本/单位贡献毛利；对照 SOM，超出可触达范围即模型不成立（武器 165）
- [ ] 现金流跑道：月度净现金、跑道月数、到首笔收入时间、垫资占用单列；毛利为正但现金持续为负按现金陷阱处理（武器 166）
- [ ] 先判模式再套口径：订阅/硬件/服务/交易/广告收入确认与成本大头不混用；分行业基准查 indicators.md（武器 167）
- [ ] 敏感性表：客户数/转化率/客单价/复购/抽成/入住率 ±30%（抽成分档）；标出最敏感变量；单点假设不进结论（武器 157）
- [ ] 付费验证前置 + 漏斗防误杀：开发前 3 意向金/5 深访；上线配曝光→点击→试用→付费漏斗与最小曝光量；Kill 前先区分没流量还是没需求（武器 158）
- [ ] 样本功效与监测阈值：定义最小样本量与基准率；外部风险配监测指标/频率/触发阈值；DEFER 写明重新评估条件（武器 159）
- [ ] IP 与合规：拆解竞品剧本/prompt 版权边界、AI 生成标注、肖像隐私授权、可复制性护城河逐项核对；版权/退出落书面（武器 160）
- [ ] 收益反推可行性：年收益反推客户数/团数/触达量，对照渠道现实；与"难接"冲突的收益档下调或标天花板；提升假设给 baseline 与敏感性（武器 161）
- [ ] 图表标签精度：禁止硬编码 0 位小数；按整组 max 定精度（<10 两位/10-100 一位/≥100 零位）；同图精度统一；<10 量级必查小数位
- [ ] 坐标轴余量：r/y 轴上限留 15-20% 余量；满分标签少外偏；出图后查边界顶点标签是否完整、是否压轴名/飞出坐标区
- [ ] 增速口径：growth 传百分数数值（20% 传 20.0）；误传小数会自动×100 并警告；出图核对右轴 % 号，未把 20% 读成 0.2%
- [ ] 框架边界：开工前查 framework.md 边界表，确认每个框架"何时不该用"不命中；单次核心框架 ≤3 个叠加，不堆不适用模型

**成稿规范（按档位裁剪；概览扫描版只过"三档通用"，不被重流程 checklist 拖慢）**

*三档通用*
- [ ] 执行摘要含可验证结论 + 量化数据点；无"很大、很多、前景广阔"等空泛词
- [ ] 报告结尾附"口径说明与待核实数据"小节，列出未核实项与下一步取数清单
- [ ] 不承诺绝对结论、不构成个股买卖建议；涉及具体投资须提示以实时数据与专业意见为准

*可行性紧凑版 / 深度决策版（经营进入类追加）*
- [ ] 决策三件套齐全：推荐做什么 + 明确淘汰做什么及理由 + 可量化止损信号
- [ ] 单位经济可复算：收入=增量×分润率×12；分润基数/实施费/渠道佣金写清（武器 148）
- [ ] 完整成本与现金流：人力人天×费率/工具算力/实施/客服/抽成/退款/税费/维护列全，算净利、回本周期与现金跑道（武器 156）
- [ ] 收入桥与盈亏平衡：客户数=触达×转化×付费；保本客户数=固定成本/单位贡献毛利并对照 SOM；先判商业模式再套口径（武器 163/165/167）
- [ ] 收益反推可行性：年收益反推客户数/团数/触达量，对照渠道现实；冲突档位下调或标天花板（武器 161）
- [ ] 期望值 + 敏感性：概率加权期望净利；关键假设 ±30% 分档，标出最敏感变量（武器 155/157）

*仅深度决策版*
- [ ] 完整财务模型：简化利润表（毛利→贡献利润→净利含税费摊销）+ 月度现金流跑道 + 竞品毛利/获客/回本对标（武器 162/164/166）
- [ ] 付费验证前置：开发前意向金/深访；上线漏斗含最小曝光量，Kill 前区分没流量还是没需求（武器 158）
- [ ] 样本功效与监测阈值：最小样本量/基准率；外部风险配监测指标与触发阈值；DEFER 写明重估条件（武器 159）
- [ ] IP 与合规：版权边界、AI 标注、肖像隐私、可复制性护城河逐项核对并落书面（武器 160）
- [ ] 正文关键数字带引用编号 [N]，文末参考资料凑齐"机构+文件+时间+定位"（武器 137）
- [ ] 图表配色统一（主色 #7A1F2B，可用 `configure_palette` 覆盖）、图注与来源齐备、中文无乱码；来源文字不重复前缀
- [ ] 图表入参长度/口径已核对（份额合计、五力 1–5 分、成本为正），无空图/退化图；标签精度与坐标轴余量达标（武器 153/154）

## 五、参考文档（按需加载，不全部读入上下文）

按下表触发点读取对应文件，未命中的文件不要预先读入，避免占用上下文；同一档位也只读本档需要的小节。

| 文档 | 内容 | 何时必读 | 何时选读/跳过 |
|---|---|---|---|
| `references/framework.md` | 八大模块 + 全部增强框架写法、PESTEL/SCP/SWOT/护城河、交叉验证 checklist | 深度决策版、可行性紧凑版必读；概览版只读 PESTEL/五力/SWOT 小节 | 纯快速问答、只给一句话判断时跳过 |
| `references/data-sources.md` | 三级来源、信源三层过滤与软文指纹、分行业检索关键词、口径核查 | 凡需检索取数的任务必读（三档通用） | 仅整理用户已给材料、无需外部检索时只读口径核查节 |
| `references/indicators.md` | 分行业指标清单与预警线（科技互联网/高端制造/服务业/消费/医药/能源环保/教培等） | 涉及经营、竞争、单位经济判断时按行业取对应小节 | 纯宏观定性描述、无量化判断时可跳过 |
| `references/financial-model.md` | 财务测算主线、五类商业模式口径、收入桥/成本分类/盈亏平衡/现金流跑道公式、假设表模板、财务红旗 | 凡要算赚不赚钱、回本、单位经济、三档收益时必读（紧凑/深度版） | 概览版只读毛利结构一句话；纯定性不测算时跳过 |
| `references/report-outline.md` | 三档空白骨架（A 概览 / B 深度 / C 紧凑） | 成稿阶段按所选档位读对应一套骨架 | 仅做口头分析、不出成文时跳过 |
| `references/examples.md` | 可复制提示词模板与案例样例、脚本使用纪律 | 首次使用、不确定如何下指令时读模板节 | 已熟悉流程后跳过案例细节 |
| `references/script-api.md` | 8 图表 + 7 Word 函数签名、数据形状、报错对照、组装顺序 | 调用脚本出图/排版 Word 前必读 | 纯文字 Markdown 报告、不调用脚本时跳过 |
| `references/extended-weapons.md` | 延伸武器：融资条款、组合仓位/对冲、组织 HR、工程 SRE、合规风险工程、垂直领域深档（医疗/体育/航天/能源等） | 任务明确涉及对应场景时按标题检索 | 常规行业调研、经营进入决策时跳过 |
| `scripts/generate_report_template.py` | 8 类图表函数 + Word 排版工具函数（入口已做中文入参校验） | 需要真实出图/排版时按 `script-api.md` 调用，不必通读源码 | 不产出图表/Word 时不加载 |

**按档位裁剪原则**：概览版只读 framework 的基础框架小节 + data-sources 过滤规则 + 对应骨架，不读估值四法/BCG/Fermi 细节；深度版才完整读 framework 增强模块与 indicators 对应行业节。

## 六、版权与使用说明

- 本技能的方法论、提示词、参考文档与 `scripts/generate_report_template.py` 由作者原创，可免费用于行业研究、商业分析与内部报告场景。
- 脚本依赖的 matplotlib、numpy、python-docx 为第三方开源库，各自遵循其原始许可证（详见各库官网）；本技能不修改、不重新分发这些库本身。
- 本技能不内置联网检索、不携带任何外部 API Key；产出报告中的事实与数字须由使用方自行检索核实，技能本身只提供方法论骨架、图表与排版工具。
