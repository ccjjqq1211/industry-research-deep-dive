# 延伸武器附录（按需加载，不读入主上下文）

> 本附录收纳与"行业调研 / 经营进入决策"主线关系较弱的跨领域武器，由主文件 `SKILL.md` 决策收敛段剥离而来，编号与原文一致。
> 仅当任务明确涉及对应场景（融资谈判、组合仓位、组织设计、线上 SRE、医疗/体育/航天/能源等垂直判断）时，再按标题检索本附录；常规行业调研不加载本文件。

## 索引

### 融资交易与条款
- ⑲ VC 软筛 8 维加权 + 阶段基准
- ⑳ Term Sheet 条款级红线（融资谈判武器）
- ㉑ 创始人协议 + 反向尽调 VC
- ㉓ SaaS 资本效率 benchmark（董事会仪表盘双阈值）
- ㊹ 谈判/融资/董事会博弈
- 87 SPA 条款与 MAC
- 88 广告 ROAS 与保险决策
- 92 Tech 合同全流程（红旗 + 谈判 + NDA）
- 93 供应商尽调与法律风险评级

### 投资组合与交易工程
- ㊺ 实物期权（Real Options）
- 52 仓位工程（Position Sizer）
- 53 回撤熔断与出手纪律
- 54 组合再平衡与下行风险预算
- 55 事件驱动 edge（隐含概率反推）
- 56 因子打分→仓位闭环（CANSLIM 式）
- 57 敞口天花板三态闸门
- 58 多信号复合打分与信号放行
- 115 Risk Parity 与组合构建
- 116 Factor Crowding & Timing
- 117 跨资产相关性与压力分散
- 118 Pairs Trading & Event-Driven
- 119 期权定价与尾部对冲
- 120 Cap Rate 与房地产估值
- 121 基建债务与 Project Finance
- 122 数字基建与社会基建
- 123 可再生 P50/P90 与 PPA
- 124 油气 / Carbon / ARO
- 125 商品周期与农地

### 组织与人力
- 66 HR 量化体系（CHRO 视角）
- 67 招聘与反馈晋升
- 68 目标设定与会议治理
- 69 深度工作与产品评审
- 96 晋升阶梯与 Stage Router

### 工程与 SRE
- 70 技术债审计采样纪律
- 71 微服务拆分时机
- 72 API 版本化 breaking 判定
- 73 SRE 监控告警与 On-call
- 74 性能优化停手规则
- 75 慢乱系统修复顺序
- 77 分布式可靠性工程（缓存 + Resilience + 并发事故）
- 82 推荐系统与产品工程化

### 合规与风险工程
- ㊻ 风险分级工程（DPIA + ISO 14971）
- ㊼ STPA 与 Expect-the-Unexpected（系统级故障穷举）
- ㊽ 产品出海合规门槛速查
- 51 合同与文案合规
- 91 气候合同与 CSRD
- 94 危机 24h 分诊

### 垂直领域深档
- 105 兵棋裁判资源分配（Wargame Tier）
- 108 航天 Mass Margin 阶梯与任务窗口
- 109 TRL 里程碑与国防采购
- 110 体育/下注 Edge 纪律
- 111 临床诊断阈值（ACS/卒中/房颤/心衰/脓毒症）
- 112 预防医学分层（VTE/高血压/COPD/宫颈癌/IHC）
- 113 法律诉讼 Pre-Trial 计算
- 114 保险精算与 RBC 动作层级
- 126 学习科学（SM-2 / Retrieval / Deliberate Practice）

---

**⑲ VC 软筛 8 维加权 + 阶段基准**：Team 25% / Market 20% / Product 15% / Traction 15% / Business Model 10% / Competition 8% / Financials 5% / Risk 2%（"风险排最后因为每个好公司都有风险"）。**加权 ≥7.5 且无单项 <4 = PASS；6.0-7.4 或一项 <4 = CONDITIONAL；<6.0 或任一单项 <3 = DECLINE**。阶段基准：Seed MRR 月增 15-20% MoM；Series A ARR $1-3M 且 3x YoY；LTV:CAC >3、SaaS 毛利 >60%、payback <18 月。


**⑳ Term Sheet 条款级红线（融资谈判武器）**：
- **稀释基准**：Pre-seed 10-20%、Seed 15-25%、A 轮 20-30%；单轮 >30% 或创始人 A 轮前 <50% 即红旗。
- **清算优先权**：1x non-participating 是底线；participating（double dip）或 2x+ 在 Seed/A 轮**绝不接受**；若谈 participating 必须 cap 在 2-3x。
- **反稀释**：broad-based weighted average 标准；narrow-based 尽量拒；**full ratchet 是死亡螺旋必须拒**。
- **董事会**：Seed=3 席（创始人 2+投资人 1）；A 轮=5 席（2+2+1 独立）；投资人占多数即红旗。
- **期权池**：pre-money pool 只稀释创始人，**必须要求 post-money pool**（双方共担）。
- **Binding vs Non-Binding**：只有 no-shop 30-45 天、保密、费用上限、governing law 是 binding；经济/治理条款全是 non-binding。个人担保（personal guarantee）在创业公司直接拒。


**㉑ 创始人协议 + 反向尽调 VC**：
- **反向 vesting**：4 年月度 + 1 年 cliff（第 12 月一次性 vest 25%，之后每月 1/48）；double trigger（CIC + 12-24 月内无因解雇/好理由辞职）是市场标准；single trigger 是 founder-friendly 让步。**83(b) 选举 grant 后 30 天内必须提交，错过不可补**。Good leaver 行权窗口可延 12 月，Bad leaver 30-90 天。
- **创始人之间**：Reserved Matters（调期权池/加创始人/卖公司/改 vesting/超阈值举债）要 75% 或全票；Drag-along 阈值建议 >50-75% + 价格底线；Buy-sell（Russian roulette）有资本方总能赢，写之前要懂后果。
- **反向尽调 VC**：4 维契合评分（Sector/Stage/Check Size/Geography），3+ 绿无红=HIGH、2+ 红=LOW 不浪费时间；先查该 VC 是否已投竞品；新基金关闭/新合伙人入职/近期投同品类 = Why Now 窗口；问 portfolio CEO"董事会参与度/困难时期支持吗/后续轮跟投吗"。


**㉓ SaaS 资本效率 benchmark（董事会仪表盘双阈值）**：
- **Rule of 40 = 收入增速% + 利润率%**：>40 健康、25-40 可接受、<25 危险。
- **Magic Number = (本季收入−上季收入)×4 / 上季 S&M**：>0.75 高效可 scale、0.5-0.75 先优化、<0.5 修 GTM 再加投。
- **CAC Payback**：<12 月优秀、12-18 可接受、>24 月危险；**4:1 LTV:CAC 配 36 月 payback = 现金陷阱**，3:1 配 8 月反而更好。
- **NRR >110% 健康（红 <100%）、GRR >85% 年（红 <80%）**；Pipeline Coverage 3-5x 配额（红 <2x）；Quota Attainment 60-70%（红 <50%）。
- **Burn Multiple = Net Burn / Net New ARR**：<1.0 卓越、1.0-1.5 好、1.5-2.0 可接受、>2.0 低效。
- **Runway**：12+ 月健康、6-12 月可控、<6 月危机；**在 6-9 月 runway 时启动融资，不是 3 月**。
- 反向诊断：**"太贵"出现在 >40% 丢单原因里 = 价值呈现问题不是定价问题**；<20% 客户对价格有异议 = 定价过低。单客户 >15% ARR = 董事会必提的单点故障。


**㊹ 谈判/融资/董事会博弈**：
- **谈判权力指数 25 分三档**：BATNA 强度 / 替代方案数 / 时间压力 / 信息差 / 关系资本——打分 <10 别硬刚，10-17 中规中矩，>17 可以激进。
- **MESO 三方案**：同时给对方 3 个方案（自己最想的+两个稍差但都优于现状的），比单点报价更能探真实偏好。
- **无免费让步**：每次让步必须换对方一个等价让步；单方面连续让步 = 教对方继续压。
- **VC pitch kill test**：10 发子弹（10 个最致命质疑）每个都要有答案；6 种 VC persona（保守/激进/赛道/财务/战略/跟风）各有非理性死线，分别准备。
- **董事会 12 种 coup move**：倒阁常见动作（拉拢独立董事/制造合规事件/泄露坏消息/发起股东诉讼/聘请第三方顾问质疑管理层等）及 counter——创始人要提前识别信号。


**㊺ 实物期权（Real Options）**：
- **扩张 NPV = 静态 NPV + 期权价值**；判决规则：扩张 NPV>0 即使静态 NPV<0 也要做；**扩张 NPV<0 但期权价值>0 时应"等待/推迟"而非放弃**——DCF 会系统性低估有灵活性的项目。
- **7 类期权映射**：推迟=看涨 / 扩张=看涨 / 收缩=看跌 / 放弃=看跌 / 切换=期权组合 / 复合=期权的期权 / 彩虹=多资产期权。
- **资产残值思维**：流动资产（通用人才/可迁移代码）残值高，定制资产（专属模具/独家关系）残值低；决策时优先保留"可推迟/可扩张/可切换"的结构，少做不可逆 all-in。


**㊻ 风险分级工程（DPIA + ISO 14971）**：
- **DPIA 触发**：EDPB 9 条标准（打分/画像/系统性监控/敏感数据/大规模/数据匹配/弱势群体/新技术/阻止行权），命中 ≥2 条 = 必须做 DPIA。
- **L×S 分数段**：Inherent Risk = Likelihood × Severity（1-5）：20-25 CRITICAL / 12-19 HIGH / 6-11 MEDIUM / 1-5 LOW。缓解后残留风险仍 HIGH+ → 必须事先咨询监管机构才能上线。
- **ISO 14971 频率带**：P5 Frequent >10⁻³、P4 10⁻³~10⁻⁴、P3 10⁻⁴~10⁻⁵、P2 10⁻⁵~10⁻⁶、P1 <10⁻⁶；S1-S5 从"不便"到"死亡"。
- **控制层级固定顺序**：本质安全设计（消除危险）> 防护措施（报警/联锁）> 信息（警告/培训）——写 warning 是最弱一档，不能当主要控制。
- **AFAP ≠ ALARP**：**不允许用"成本太高"作为风险可接受的理由**——成本只能影响"上不上市"，不能影响"风险接不接受"。


**㊼ STPA 与 Expect-the-Unexpected（系统级故障穷举）**：
- **STPA 4 类 UCA（不安全控制动作）**：(a) 在不该给的上下文给了；(b) 该给的时候没给；(c) 时序/顺序错了；(d) 停太早/持续太久。适合人+系统+Agent 闭环。
- **Expect-the-Unexpected 8 类失败 taxonomy**：输入 / 状态与时序（竞态/重试/部分执行）/ 外部依赖 / 资源与成本膨胀 / 鉴权 / 时钟时区 / 钱与 SaaS / 失败的失败（错误处理本身崩了）——新功能上线前必须全走一遍。
- **双 pass**：正向走 taxonomy + 反向 pre-mortem（"假设它已经在生产炸了，narrate 全过程"）——正向漏的反向补，单 pass 必漏。
- **结尾禁止虚假安全感**：必须念"这是已知失败类清单，不是正确性证明"，禁止写"现在安全了"。


**㊽ 产品出海合规门槛速查**：
- **GDPR**：6 个合法基础选一个（同意/合同/法定义务/重大利益/公共任务/合法利益）；Art.22 完全自动化决策（封号/风控/录用）必须有有意义的人工复核；数据泄露 72 小时内通报监管。
- **HIPAA**：18 个标识符去干净 + 无再识别知识 = Safe Harbor 匿名化；加密行业事实标准 AES-256 at rest + TLS 1.2+ in transit；记录保留 6 年。
- **SOC 2**：5 个 Trust Services Criteria 里只有 Security 强制；Type 2 要 6-12 个月运行期间证据（不是某一天快照），证据必须 contemporaneous；供应商风险四级：Critical 每年全审 / High 每年问卷 / Medium 每半年 / Low 轻量 onboarding。
- **SOX ITGC 抽样量按频率**：每日→25、每周→5、每月→2、每季→2、每年→1、自动化→test-of-one；离职 deprovisioning 24-72 小时内完成。
- **EU AI Act**：4 级风险（不可接受/高风险/有限透明/最低）；罚则三档 €35M 或 7% / €15M 或 3% / €7.5M 或 1%；GPAI 训练算力 ≥10²³ FLOPs 触发义务，≥10²⁵ FLOPs 推定系统风险；**Profiling override**：只要在对自然人做画像，Annex III 例外条款全部失效，一律按高风险算。
- **NIST AI RMF**：EEOC 4/5ths rule 0.80；漂移告警 accuracy 下降 >5% 自动触发人工 review；第三方模型必须作为风险登记册独立一行（不能写在"缓解"附注里）。


**51 合同与文案合规**：
- **合同条款 1-10 分**：1-3 低 / 4-6 中 / 7-10 高；7+ 必须给出"替换条款文本"而不只是吐槽。
- **6 类隐藏陷阱专门猎**：定义区埋雷（"服务"定义宽到把未来工作都装进去）/ 交叉引用陷阱 / 子子条款里埋的 carve-out / 无限期 survival / 通过引用并入的外部文件 / 定义漂移。
- **Top 5 优先修复清单 + 总财务敞口估算**：把每条高风险换算成钱（"无上限赔偿第三方 IP 索赔"），汇总成 worst-case。
- **中国广告合规四阶段流水线**：定性分类 → 通用红线 → 行业专项（房地产/食品/医疗/教育等 12 个行业按需加载）→ 报告。**政治/公共价值一票否决**，命中即"不予通过"不进后续审核；原则"有疑从严"。


**52 仓位工程（Position Sizer）**：
- **1% 规则**：单笔风险默认占账户权益 1%，绝不在非常理由下超过 2%；股数向下取整（floor，绝不向上凑整）。
- **组合热度（portfolio heat）**：所有未平仓风险之和不得超过账户权益的 6-8%——这是"总敞口上限"，比单笔上限更紧。
- **约束取最紧者**：单笔仓位 ≤10%、单行业 ≤30%；多约束同时生效时取最紧那条。
- **集中度红线**：单持仓 >10-15% 报警、单行业 >30-40% 报警；最优持仓数 15-30 个（<10 过度集中、>50 过度分散）；用 HHI 指数量化。
- **恢复不对称**：-20% 需 +25% 回本、-30% 需 +42.9%、-40% 需 +66.7%、-50% 需 +100%——小回撤必须早掐。


**53 回撤熔断与出手纪律**：
- **回撤五级响应表**：0-5% 正常 / 5-10% 减仓 25-50% / 10-15% 只留最小仓 / 15-20% 停新仓只管理旧仓 / >20% 全停复盘。
- **连亏熔断**：连亏 3 笔减半仓、5 笔只留最小仓、7 笔停 24 小时全面复盘；组合波动率 >2 倍滚动均值 → 敞口砍半。
- **日/周亏损停手线**：日亏 -2%（保守）/-3%（中等）/-5%（激进）立即停手；周亏 -5% 减半仓、-7% 最低仓、-10% 全停。
- **2R 最低盈亏比**：只做盈亏比 ≥2:1 的机会（40% 胜率即可盈利）；止盈分档：2R 先平 50%、剩余 50% 用移动止损跑。
- **绩效分档**：利润因子（毛利/毛亏）1.5 合格、>2.0 优秀；Sharpe 1.0 算好；Kelly 算出后只敢用 1/4；ATR 止损 1.5-2 倍 ATR。


**54 组合再平衡与下行风险预算**：
- **再平衡触发**：任一权重偏离目标 >2% 才动作；且只在"期望效用改善 > 往返交易成本"时再平衡（否则不动）。
- **过拟合警报**：传统资产回测 Sharpe > 2.0 就要怀疑过拟合；预期收益扰动 ±50-100bps、相关性扰动 ±0.05-0.10 测权重稳定性。
- **VaR 三法并列**：历史法（分位数）、参数法（z 分数）、Cornish-Fisher 修正（把偏度/峰度塞回去，fat-tail 更准）；**VaR 不够，必须配 CVaR/期望短缺**（尾部平均亏损）。
- **滚动窗口 63 天（≈3 个月）**算滚动 Sharpe/VaR/回撤；波动率分 regime：年化 <10% 低、>20% 高，中间正常。
- **压力测试内置 5 个历史危机剧本**（2008、2020 疫情、2022 加息、2000 互联网、2010 Flash Crash）；蒙特卡洛 1 万次、21 天 horizon、波动率放大 2 倍，报 10% 亏损概率。


**55 事件驱动 edge（隐含概率反推）**：
- **隐含成功率 = 下行 /（下行 + 上行）**；对比自己估计的概率，差值就是 edge。
- **年化利差 =（毛利差 / 当前价）×（365 / 距交割天数）**，再和资本成本/借券成本比；**毛利差 < 2×持有成本的仓位直接标记为"边缘"（marginal）**，不做。
- **敏感性三档压力测试**：完成概率 ±10-20%、break price ±5-15%、延期 +30/+60/+90 天。
- **止损触发器锚定"基本面里程碑"**（监管反对、融资撤回、诉讼败诉），而非任意价格位。


**56 因子打分→仓位闭环（CANSLIM 式）**：
- **七因子权重表**：当季盈利 15% + 年增长 20% + 新东西/新高 15% + 供需 15% + 领导股/相对强度 20% + 机构 10% + 大盘方向 5%。
- **评级→仓位直接映射**：90+ 激进买 15-20% / 80-89 强买 10-15% / 70-79 买 8-12% / 60-69 回调买 5-8%。
- **大盘开关（M component）一票否决**：M=0（熊市）时不管个股分多高都不买，提 80-100% 现金；3/4 股票随大盘走。
- **子项打分阈值**：季度盈利增 50%+ 满分、30-49% 80 分；3 年 EPS CAGR 40%+ 满分；量价累积比 ≥2.0 满分。


**57 敞口天花板三态闸门**：
- **先定总敞口天花板（0-100%）再选个股/项目**：8 个维度（市场宽度、趋势参与度、宏观 regime、顶部风险、底部确认、主题、行业、机构流）各自 0-100 打分合成。
- **三态动作闸门**：NEW_ENTRY_ALLOWED（可新开仓）/ REDUCE_ONLY（只许卖不许买）/ CASH_PRIORITY（激进提现金）；输入不完整或冲突时默认降敞口。
- **数据完整性纪律**：跑后必须核对 inputs_provided vs inputs_missing，缺一个维度就把置信度封顶、该维度标"降级"，不许手动把它折进敞口决策。


**58 多信号复合打分与信号放行**：
- **固定权重合成 0-100**：恐惧贪婪指数 40% + 新闻情绪 40% + 动量 20%；分档 0-20 极度恐惧 / 21-40 恐惧 / 41-60 中性 / 61-80 贪婪 / 81-100 极度贪婪。
- **新闻按近度衰减加权**：权重 = 1/(1 + 已过小时数/12)，12 小时半衰期；关键词分强/中/弱三档（±0.3/±0.2/±0.1）。
- **极端读数当反向指标**：极度贪婪时考虑止盈/减仓，极度恐惧时反而找机会；某数据源挂了就把权重归一化到剩余源（优雅降级）。
- **信号多门验证**：6 阶段全过（6/6）才算可执行；14 个熔断开关任一触发就拒绝出手；置信度 <40% 直接放弃、中等信号需 ≥60%、强信号需 ≥70%。
- **异常检测三件套**：Z-score、IQR、**Benford's Law 抓数据造假**（首位数字分布偏离预期 = 数据被人为修饰过）。


**66 HR 量化体系（CHRO 视角）**：
- **强制绩效分布（校准会硬指标）**：5 分 Exceptional 5-10% / 4 分 Exceeds 20-25% / 3 分 Meets 50-60% / 2 分 Needs Improvement 10-15% / 1 分 Underperform 2-5%。2 分进 PIP，30-60 天、3-5 个可衡量目标、每周 check-in。
- **管理幅度硬阈值**：工程 IC manager 5-8 人（>10 没 coaching 时间，<4 多余层级）；非工程 6-10；MOM 4-7；VP 5-8。
- **股权授予按阶段**：Seed 期 IC 0.25-1.0%、Senior 1.0-2.5%、VP 2.0-5.0%；Series A 砍到 0.05-0.25% / 0.25-0.75% / 0.5-2.0%；Series C+ 再砍 5-10 倍。
- **留任风险 6 因子打分（1-3 分/项，总分 6-18）**：6-8 低风险季度看；9-13 中风险 30 天内主动谈话；**14-18 高风险 7 天内 CEO 介入**。tenure 在 18-24 个月 = cliff danger 加权。
- **HR 指标红旗**：regrettable attrition >10%（红线 15%）、eNPS <0、time to fill >45 天、offer acceptance <85%、内部晋升率 >25%。


**67 招聘与反馈晋升**：
- **招聘漏斗 benchmark**：Application→Screen 40-50%；Screen→Interview 30-40%；Interview→Offer 15-25%；Offer→Accept 80-90%；Time to fill 30-45 天；90 天留职率 80%+。
- **评分卡权重**：Technical depth 40% / Problem solving 20% / Communication 20% / Culture 20%，每项 1-5 分；每轮面试官必须**独立打分后再 debrief**（防锚定）。
- **Unsell Email（offer 阶段必做）**：发一封邮件把公司所有缺点、风险、坑全列出来，候选人读完还愿意来 = A+ hire。
- **Reference check 是第一信号**：直接问 reference"他是不是 top 1%？你会不会 enthusiastically rehire？"——30 分钟人造面试场景永远比不过跟他共事几年的人。
- **GAIN 反馈四段** = Goal（共同目标）→ Actions（具体观察到的行为，不是评判）→ Impact（对我/团队的影响）→ Next actions（who/what/by when）。Observations vs Judgments 硬规则：说"你这三周有两次迟到 15 分钟"，不说"你不专业"。
- **WWW 行动清晰度测试**：每个 action item 必须有 Who / What / When 三个词，缺一 = 不是真 action。
- **Brag Doc / Wins Folder**：实时记录 metrics / 截图 / 时间线，不要等到 review 季才开始翻；晋升 champion 需要一页纸，列你最近 6 个月 3 个最大业务结果 + 你和下一级的 scope overlap。


**68 目标设定与会议治理**：
- **Radical Focus**：一个季度不要 20 个 OKR，单季度只压一个最重要目标——否则"single most important thing"根本不存在。
- **1-Step Proximity**：team goal 离 company goal 不能超过 1 步；cascade 到第 3 层就把战略意图丢光了。
- **用绝对量，不用转化率**：转化率最容易被"把漏斗口收窄"刷上去；只看 total users hitting milestone。
- **Annie Duke 分离原则**：会议里只做 discuss，discover 和 decide 都异步完成；会前读完材料，会中只辩论+拍板。
- **Note-and-Vote**：先每人静默写意见，再开口讨论——防止 groupthink 和 loudest voice 主导。
- **会前五维干系人画像**：权力 × 利益四象限分类（高权高利重点管理 / 高权低利令其满意 / 低权高利保持告知 / 低权低利监督）；must/should/nice 排序预期。


**69 深度工作与产品评审**：
- **90 分钟 = 最小 viable block**（warmup 占 20%）；45 分钟 warmup 占 40% 只够续做旧任务；25 分钟 warmup 占 70% 根本不算深度工作；120 分钟是默认目标。
- **每次中断成本 ≈ 23 分钟**（re-immersion 成本）。每小时 0.5 次中断 = 80% 产出；1 次 = 60%；2 次 = 30%；3+ 次 = 10%。
- **角色深度工作比例**：IC 40-60%（每天 2-4h）；Senior IC/Tech lead 30-40%；Team manager 20-30%；Director+ 10-20%。**每天真正深度工作上限 3-4 小时**。
- **2 分钟 wedge 陷阱**：从 120 分钟 block 里切走 30 分钟开会，实际损失是整个 120 分钟（变成两个 <90 分钟的废块）。
- **产品评审 P-Strat/P0/P1/P2 四阶段**：P-Strat（长期战略）/ P0（机会和问题）/ P1（方案）/ P2（上线后表现）——必须先对齐问题再讨论方案。
- **Project Murder Board**：2 页计划交给聪明的外部人猛攻——不是内部评审，是外部攻击。Uncertainty × Impact 2x2 决定 skip-level 介入深度。


**70 技术债审计采样纪律**：
- **债务藏在"最大文件 × 最常改动文件"的交集里**——取 LOC 前 20 大文件 ∩ 近 6 个月 git churn 前 20 文件，交集即审计重点；不要凭肉眼扫全仓。
- **god file >500 LOC、同一逻辑在 ≥3 处复制、存在"没人用的抽象"** 即记一条 finding；每条必须带 `file:line`，没有引用的 finding 是 vibe，不会被修。
- **"看起来烂但其实没问题"这一节是强制项**——若为空说明审计不够深；这节逼模型把考虑过但放弃的误报写出来，是区分真审计和清单复读的关键。
- **ADR 触发即停**：发现自己正在写一段长注释解释"为什么"——这段理由该进 ADR；引入新项目没有的新依赖、建立别的代码必须遵守的新模式、在两个以上真实选项间做不显然 tradeoff——先提 ADR 再写码。


**71 微服务拆分时机**：
- **一个 bounded context 至多一个服务**；要拆出第二个必须有"不同伸缩需求"的硬理由，否则就是 over-decomposition。
- **服务网格在部署满 5 个服务之前不要上**——先裸跑，5+ 之后再加。
- **先部署分布式追踪，再开始第一次抽取**——没有 observability 的迁移等于盲飞。
- Strangler Fig 回滚触发：新服务错误率超阈值持续 Y 分钟 → 网关 5 分钟内切回 monolith；cutover 后双写保留数周以便重放。
- 一个服务必须且只能由一个命名团队 owning；shared ownership = no ownership。


**72 API 版本化 breaking 判定**：
- **拿不准就默认 Breaking**。响应里**新增 enum 值是 Breaking**（客户端 exhaustive switch 会 fall through）；**改分页默认 page_size 是 Breaking**；**收紧输入校验（max length 100→50）是 Breaking**。只有"加可选字段 / 加可选 query 参数 / 加新 endpoint / 放松校验"才是非破坏。
- **同时在架的 Stable+Deprecated 版本 ≤ 2 个**；发布 v3 时必须在同一公告里给出 v1 的 sunset 日期。
- Deprecation 时间线：T-0 公告 + 封新客户接入 → T-30 天警告 → T-7 天最终警告（**该客户日流量 >100 req 就直接找对方工程负责人**）→ sunset 日返回 `410 Gone` → T+30 天撤路由。
- SDK 大版本与 API 大版本 1:1 对齐，**SDK EOL 比 API sunset 晚 90 天**。


**73 SRE 监控告警与 On-call**：
- **饱和度硬阈值**：CPU >80% 持续 5 min、内存 >85%、DB 连接池 >75%、磁盘 >75%。
- **错误率分级**：5xx >1% 连续两个 5-min 窗口 = P2；5xx >5% = P1 立即 page（不等）。p99 >2× SLO 持续 3 min = P2；p99 超 SLO 连续 5 min = P1（error budget burning）。
- **业务指标必须至少配一个 alert**：cache 命中率 <60%、后台 job 成功率 <99%、核心动作成功率 <95% 持续 10 min、RPS 比昨日同时段掉 >50% 持续 5 min = P1。**基础设施全绿但业务路径静默失败是真实事故形态**。每个 alert 必须配 on-call 具体动作；"investigate"不算动作。
- **Escalation 矩阵**：30 分钟诊断不出 → tech lead；客户面影响 → 立即；DB 问题 → DBA 立即；**故障 >1 小时 → 直接打电话给 EM**。
- **rollback 命令必须背下来且最近真跑过**——从没跑过的回滚在最需要时会失败。
- **Postmortem 三分类**：防复发 / 提检测 / 提响应；action item 禁用语："improve monitoring"、"increase resilience"、"better testing"——不可关闭的 action item 是失败。Detection lag 和 resolution time 一样重要。


**74 性能优化停手规则**：
- **停手规则（满足任一即停）**：measured improvement <5% 且在 benchmark 噪声内；剩余 CPU 在硬件指令（AES-NI/SIMD/P-256）里——你打不过硬件；剩余 allocs 来自 runtime 本身（GC/goroutine stack）；剩余优化要 >3 文件 / >100 行——那是 refactor，不是 perf commit。
- **投入回报红线**：一个 fix 要 >1 天且在 hot path 上省 <20%，defer。
- **读 profile 看 `cum`（累计）不是 `flat`**——flat 高的是 runtime（GC/malloc），要沿调用链往上找触发它的用户代码。
- **Amdahl 定律封顶**：在占请求 5% 的代码上做 10× 加速 = 总提速 4.5%；profile 决定打哪里，不是 code review。


**75 慢乱系统修复顺序**：
- **Phase 1 是硬闸门**：pin behavior（characterization tests 拍住现状）+ 记录 baseline（p50/p95/p99 + 真实数据量下的吞吐），两件事缺一不可；未 pin 行为的重构是赌博，未测 baseline 的优化是猜。
- **最便宜先修顺序**：算法/N+1 → 垂直扩容 → cache-aside（带 TTL + 明确失效事件）→ 把慢活挪到队列 → 只读副本 → **shard 只在有证据后**。先修 O(n²) 比上缓存值钱。
- **Every change 进 Optimization Ledger，带 before/after**；不挪动数字的改动 revert 掉——"没收益的复杂度就是纯债务"。
- **Little's Law**：in-flight = arrival × latency，所以降延迟本身就是扩容。


**77 分布式可靠性工程（缓存 + Resilience + 并发事故）**：
- **缓存候选 = 高频次 × 低变化率**；cache-aside 是默认；**永不无 TTL 缓存**——哪怕"永久数据"也给 1 小时以上 TTL 当安全网。**命中率 <80% = TTL 太短或数据变得太快，缓存本身是负资产**；key 加版本前缀以便整体失效旧 schema。热门 key 防 stampede：分布式锁 `SET NX EX 10`。
- **Retry 只在一层**：port 层声明一次；上层不要再 retry——客户端自带 3 次重试你再包 3 次 = 9 次打在已经在抖的依赖上。**内层 timeout 严格小于外层预算**。**一个依赖一个 circuit，按依赖命名，不要按方法命名**。
- **按目标规模测，不要按最小规模测**：O(n²) 在 1 天数据上看不见，1 个月数据上致命。**并发度不要从 N=1 外推**：测过 throughput×N 在饱和后掉 5-20×；`PARALLEL ≈ nproc/cpu_per_unit` 再留 20-30% 余量。
- **Healthcheck 要浅**：进程活着就报 healthy，依赖状态报"上次已知状态"，**绝不在探针里 live ping 依赖**——一次 500ms 抖动 → 探针失败 → SIGKILL → 级联。**没诊断前不要 reboot/scale/reset**：给崩溃循环扩容 = 制造更多崩溃循环。


**82 推荐系统与产品工程化**：
- **六阶段架构**：Source→Hydrator→Filter→Scorer→Selector→SideEffect。顺序不能乱：先过滤再打分（打分贵）、side effect 必须异步不阻塞响应。**在线延迟预算 100-300ms**；offline 预计算+online 排序是默认 hybrid。
- **单分 vs 多动作预测**：单分=改行为要重训；多动作=预测 read/like/share/skip/report 概率，serving 时加权——**需要频繁调参时选多动作**。候选隔离打分默认（确定性、可缓存），joint 打分只在有明确 batch-aware diversity 需求时用。
- **Hook 习惯模型四步**：Trigger（外部→内部）→ Action（极简行为）→ Variable Reward（可变奖励）→ Investment（用户投入增加回头概率）。**内部 trigger 才是 habit 终点**：外部 push 用完即走，情绪（无聊/焦虑/社交确认）驱动的打开才是习惯。
- **渠道衰减定律**：每个获客渠道随时间 CAC 必然上升，要在当前渠道还好用时测试下一个。**Activation < benchmark 时投 activation，不要投 acquisition**。


**87 SPA 条款与 MAC**：
- **Warranty limitation period**：fundamental warranties 7 年，general warranties 通常 18-24 个月。**Basket 分 tipping vs non-tipping**：tipping = 超过门槛后从第一块钱赔；non-tipping = 只赔超过门槛部分。
- **Tax indemnity 通常 uncapped 或 cap = 100% deal value**（区别于 general indemnity 10-25%）。**Non-compete 2 年**。**Long-stop date 必须写死**，否则 MAC 后买方无限期拖。
- **MAC 案例法 IBP v Tyson**：Delaware 法院要求 MAC 必须"**substantially threatening to long-term earnings capacity**"——一般经济衰退、短期波动不算 MAC。
- **卖方必须争取的 MAC 排除项**：general economy、industry-wide decline、COVID-type pandemic、war、failure to meet projections、changes in GAAP。


**88 广告 ROAS 与保险决策**：
- **Break-even ROAS = 1 / contribution margin rate**。60% 毛利 → break-even 1.67×，不是行业流传的 4×。**基准：~35,000 品牌电商 paid-social ROAS 中位数 1.86-1.93×，只有毛利 >50% 才盈利**。
- **Discounted payback = CAC / (monthly gross profit × annual retention)**——raw payback 3 月但 retention 70% 时变 4.3 月；**raw vs discounted 差距 >30% = retention 早期预警**。按 cohort 算 payback，不要 blended。
- **保险 deductible break-even**：Break-even years = (high deductible − low deductible) / annual premium savings；**<3 年且有应急金 → 提额**。**车价 <10× 年保费 OR <$4,000 就自保**。
- **Umbrella 触发**：可查封净资产 >$500k → 买 umbrella；coverage = 可查封净资产向上取整到 $1M。**Term life = 10-12× 年收入**；whole life 只在 estate tax >$15M 豁免额或 special needs trust 才合理。


**91 气候合同与 CSRD**：
- **Chancery Lane Project 五原则**：气候义务嵌在 core obligations 里（不是 side letter）、对齐科学（Paris/SBTi）、问责机制（定期报告+核查+违约后果）、转型路径（分阶段承诺）、协作优于惩罚。**措辞三档**：shall（强制）/ should（期望）/ may（自由裁量）——气候承诺必须用 shall，should 等于没承诺。
- **CSRD 范围阈值（2-of-3）**：>250 employees OR >€40M turnover OR >€20M total assets，满足 2 个即入范围。非欧盟公司：>€150M 净营业额在 EU + ≥1 EU 子公司。
- **ESRS E1 气候必报**：Scope 1 + Scope 2（location-based + market-based 双口径）+ **Scope 3 全部 15 类**（如 material）；GHG intensity per net revenue；2030/2050 1.5°C 对齐目标；EU Taxonomy eligible & aligned revenue/capex/opex。
- **Assurance 路径**：第一年 limited assurance → 2028 年 review 后转 reasonable assurance。


**92 Tech 合同全流程（红旗 + 谈判 + NDA）**：
- **14 个 Suspicious Clause 必红旗**：(1) "perpetual irrevocable royalty-free license to Your Data"；(2) "We may modify terms at any time"；(3) "sole discretion" + termination/suspension；(4) liability cap 无 carve-out；(5) "including but not limited to" in exclusions；(6) assignment "including M&A" 无 consent；(7) residuals clause in NDA；(8) auto-renewal notice <30 天；(9) indemnity "any and all claims" 无 materiality floor；(10) "notwithstanding anything to the contrary" 未指定 override 范围；(11) SOW deliverable 只写 "as mutually agreed"；(12) "best efforts" for critical obligations；(13) DPA 无 subprocessor 清单；(14) AI/ML 合同无 training data 使用限制。
- **AI/ML 合同 5 条非谈判 dealbreaker**：(1) vendor 不得用客户数据训练模型（除非单独 opt-in）；(2) AI 输出归属必须清晰；(3) IP indemnity 必须 cap 或单独保险；(4) 必须 commit 数据删除（不只是 anonymization）；(5) 必须保留 audit 权。
- **谈判 3-position 矩阵**：Liability cap 三档（6-12 月 fees / 12 月或合同总额 / 合同总额或 €10M+）；SLA 三档（99.5% / 99.9% / 99.95-99.99%，P1 响应 4h/1h/30min）；ETF 三档（100% 剩余 fees / 递减 75%-50%-25% / 25% 或无）；Subprocessor 三档（general authorization / 30 天通知 / prior written approval）。
- **NDA 红旗**：Perpetual confidentiality = 🔴 High（反写"2-5 年 survival，trade secret carve-out 才 perpetual"）；Return/destruction 必须加 backup carve-out。


**93 供应商尽调与法律风险评级**：
- **3 阶段时长**：Phase 1 Initial Screening（1-2 天，go/no-go）/ Phase 2 Detailed Assessment（1-2 周，6 维全评）/ Phase 3 Final Evaluation（3-5 天）。
- **6 维加权评分**：Financial 20% / Operational 25% / Compliance 30% / Security 15% / Reputational 5% / Strategic 5%。关键服务（payment/customer data/core ops）security+compliance 权重 ×2。**风险分刻度**：4.0-5.0 Low / 3.0-3.9 Medium / 2.0-2.9 High / 1.0-1.9 Critical（换 vendor 或拒）。
- **保险下限**：Professional liability €5M minimum；Cyber insurance €5M minimum for IT vendors。**Financial 红旗**：客户集中度 >30% revenue from one client；诉讼 >10% annual revenue；最近 credit downgrade。**DORA 替换窗口**：3-6 个月内能切换 vendor。
- **法律风险 S×L 1-25 分档**：1-4 GREEN（accept+季度 review）/ 5-9 YELLOW（mitigate+月度 review）/ 10-15 ORANGE（escalate senior counsel+周 review）/ 16-25 RED（immediate GC/C-suite/board+outside counsel+litigation hold）。**Mandatory outside counsel 5 类**：active litigation / government investigation / criminal exposure / securities issues / board-level matters。


**94 危机 24h 分诊**：
- **四框架各限时 2 分钟扫一遍**：Utilitarian（总伤害最小化）/ Deontological（义务与赔偿）/ Care Ethics（最脆弱者是谁、谁需要直接通话而非公开声明）/ Justice（伤害是否不成比例地落在无权者身上）。
- **四象限立即义务**：Notify now（谁有权知道）/ Stop now（什么持续伤害必须立刻停）/ Preserve（证据日志必须保全）/ Decide（哪些决定必须人来做、谁有权）。
- **输出一张 🔴/🟡 紧急度表 + 一句话"回应中最大伦理风险"**——典型句式："当前回应优先法律保护而非用户通知，风险是用透明度失败放大原始伤害。"Triage 之后才上 ethics-council 做深度审议；**先 24 小时，后长期策略**。


**96 晋升阶梯与 Stage Router**：
- **时间视野 by level**：IC = sprint→quarter；Director = quarter→1-2 年；VP = 1-2 季度→3 年；CPO = 1-2 季度→3-5 年。
- **IC 工作比例**：典型 Director 还在做 60-70% IC 活，目标降到 **20%**；12+ 个月还在 60-70% = entrenched，1-2 年还这样就该考虑 Senior IC/Principal PM 是更合法的路径。
- **新官上任节奏**：Month 1 纯诊断（问每个人"什么在顺/不顺/官方简报里听不到的/该找谁"），Month 2 验证 + 人物盘点，Month 3 才动手；**60-90 天内不要重组**。**Loudest voice bias 反制**：只在 3+ 独立信源确认的主题上行动。
- **Stage router（第一个匹配即停）**：0 customers 从未有过 → pre-revenue；**< $100K MRR 且 < 10 人** → growth；**≥ $100K MRR 或 ≥ 10 人** → scaling。**Thresholds are signals, not gates**：数字和症状矛盾时跟症状走。**Activation benchmark 18%** 且六周不动 = 问题不是加功能。


**105 兵棋裁判资源分配（Wargame Tier）**：
- **五维 rubric 每维 0/1/2，总分 0-10**：Adversary（无/被动/主动对手）× Reversibility（易/部分/不可逆）× Time pressure（月+/周/天小时）× Stakeholder（1-2/3-5/6+）× Information（全/部分/不对称）。
- **Tier 硬阈值**：0-3 Clear（单次输出）；4-6 Complicated（结构化分析单次）；7-8 Complex（交互式 3-5 回合）；9-10 Chaotic（TTX 3-8 回合）。
- **Monte Carlo 上限 N≤25**；默认 N=15。**Context budget**：>50% 全量执行；30-50% 砍 Tier 3；<30% 砍 Tier 2-3 并警告。
- **AAR 强制 7 节**：时间线 / what worked-failed / 偏差点名 / 可迁移原则 / 未走路径（2-3 条替代决策）/ actor 表现漂移 / Mermaid 可视化。


**108 航天 Mass Margin 阶梯与任务窗口**：
- **NASA/ECSS 质量 margin 阶梯**：Concept（pre-Phase A）**30%** / Phase A **20%** / Phase B **15%** / Phase C **10%** / Ready for Integration **5%** / Pre-launch <5% 增长接受；**典型 concept→launch 增长 15-25%**——concept 阶段只留 5% margin 必超。
- **Synodic period**：火星 **26 个月**、金星 13 个月；错过火星 2026 窗口（C3=8.7 km²/s²）滑到 2028（C3=12.5，**多 40% 能量**）= 26 个月额外开发成本。
- **可复用非线性代价**：boostback + landing burn + legs + grid fins 花掉 **~20-30% 一级推进剂**；经济性要求 **>10 次/年** 飞行率才摊销；landing burn 预算 drone ship ~31%、RTLS ~15%。
- **顶层硬指标**：mission success >95%、orbital insertion <10 km、system reliability >99.9%、DO-178C DAL A、phase margin ≥45°/gain ≥6dB；eVTOL EWF <0.55 + 300 Wh/kg 电池。


**109 TRL 里程碑与国防采购**：
- **TRL 里程碑数硬规则**：TRL 3→4 = **1-2 个**、4→5 = **2-3 个**、5→6 = **2-3 个**、6→7 = **1-2 个**；TRL 6+ 必须 operational-environment 测试。
- **OT cost-share 四路径**：Path A/B 政府全付（NDC work-share ≥33%）；Path C（传统 sole）performer 出 **33.3%**、政府 66.7%；Path D 政府全付但生产后续必须竞标。
- **Learning curve**：默认 **95% Crawford**；航空电子 85-92%；简单装配 95-98%。
- **Primes 加权评分**：Mission Criticality **35%** + Technical Risk **25%** + Cost Realism **20%** + Schedule Feasibility **15%**。
- **Make/buy 线**：任何占车辆成本 **>20%** 的部件自己造；SpaceX 可靠性目标 >99.9% vs Falcon 9 实际 ~99.4%。


**110 体育/下注 Edge 纪律**：
- **Edge threshold 表**：Prediction markets **5-10%**（fees 2-5% 需 buffer）；Sports betting **3-5%**（市场高效）；Private bets 2-3%；High conviction **8-15%**。
- **Kelly 公式**：f*=(bp-q)/b；**Fractional Kelly 推荐 1/4 到 1/2**——方差降 50-75%，对模型误差更鲁棒。
- **Extremizing**：Extremized = 50% + (Avg-50%) × Factor；Factor 默认 **1.3**（GJP 平均 77.6% → 86%）；预测者高度相关 1.1-1.2、很独立 1.5+。
- **Live betting**：pre-game vig 4-5%、滚球 **6-12%**；pre-commit 1-3 scenario；每场 live 预算 2 units；**最后 10% 时间不打 live**；**Cash out 几乎总 NO**（含 vig、封顶 upside 保 full downside）。


**111 临床诊断阈值（ACS/卒中/房颤/心衰/脓毒症）**：
- **ACS**：HEART 0-3 低危出院（<1% MACE）、4-6 观察、7-10 收住；hs-cTn 0h **<5 ng/L 且症状>3h → 出院（NPV>99.5%）**；0h ≥52 ng/L 或 1h Δ≥5 ng/L → 收住；door-to-balloon ≤90 min、door-to-ECG ≤10 min。
- **卒中**：静脉溶栓窗 **4.5h**；溶栓前 SBP **<185/110**；溶栓后 24h <180/105；DTN 目标 60 min。
- **房颤**：CHA2DS2-VASc 男≥2/女≥3 → Class I 抗凝；Apixaban 减量 2.5mg BID 需 ≥2 项（年龄≥80/体重≤60kg/Cr≥1.5）；华法林 INR 2.0-3.0、TTR>70%。
- **心衰 GDMT 启动护栏**：SBP≥100、HR≥60、K≤5.0、eGFR≥30；停药/减量：SBP<90、K>5.5、Cr 较基线升 >30%、HR<55；ICD 一级预防 LVEF≤35% + ≥3 月最佳 GDMT；CRT：LVEF≤35% + LBBB + QRS≥150ms。
- **脓毒症**：初始低血压或乳酸 ≥4 mmol/L → 30 mL/kg 晶体；qSOFA ≥2 项（意识改变+RR≥22+SBP≤100）；抗生素 3h/6h 窗。


**112 预防医学分层（VTE/高血压/COPD/宫颈癌/IHC）**：
- **VTE**：内科 Padua **≥4 分**药物预防；外科 Caprini **≥5 分**药物 AND 机械；出血风险：活动性溃疡 4.5、3 月内出血 4、血小板<50k 4。
- **高血压**：Stage 1 130-139/80-89 且 ASCVD≥10% 或合并 CVD/CKD/DM 才用药；Stage 2 ≥140/90 用药；≥20/10 高于目标用两药联合。
- **COPD**：FEV1/FVC<0.70；E 组首选 LABA+LAMA；**血嗜酸 ≥300/µL 才加 ICS、<100 不加**（肺炎风险升高）。
- **宫颈癌**：估计 CIN3+ 风险 **≥4% 即阴道镜**；0.15-0.54% → 3 年复查；0.55-3.9% → 1 年复查。
- **IHC**：ER 阳性 ≥1% 肿瘤细胞核染色（1-10% 低阳性单独报告）；HER2 0/1+ 阴性、3+ 阳性、2+ 需 FISH。


**113 法律诉讼 Pre-Trial 计算**：
- **Pre-trial report 必须输出**：辩护胜诉可能性 % + 原告胜诉时判决 Low/Mid/High 三档 + 比较过失抵扣 % + 推荐和解区间 $；用 venue 历史判决数据做 comparable verdicts。
- **损害乘数法**：经济损失 × 严重度系数——轻症全愈 **1.5-2×**、中症 **2-3×**、重症（手术/永久残疾）**3-5×**。**Per diem**：急性期 $200-400/天、亚急性 $100-200、残留慢性 $50-100。
- **比较过失挡规则**：纯比较按比例减；**50% 挡**：≥50% 不赔；**51% 挡**：≥51% 不赔。
- **Lodestar = 合理小时数 × 合理小时费率**（Hensley v. Eckerhart 1983）；部分胜诉按共同事实核减。
- **TRID 容差**：Zero 容差（债权人费/转让税/不可 shopping 服务逐项 $0）vs **10% 累计容差**（登记费+已 shopping 服务类别合计 ≤ LE×110%）。
- **专利损害**：Georgia-Pacific 20 因素定 royalty rate；**Panduit 四要件**（制造能力/but-for 市场份额/专利特征驱动需求/可计算利润）定 lost profits。


**114 保险精算与 RBC 动作层级**：
- **准备金充足性**：AVE 比率连续 **2 年偏离 >5%** 即标记问题；Chain Ladder + Bornhuetter-Ferguson + Cape Cod 三法交叉验证，单用一法无交叉即 flag。
- **CAT 模型**：随机事件目录 **10K / 50K / 100K+ 年**；关键重现期 **1-in-50 / 1-in-100 / 1-in-250** 的 OEP 与 AEP；董事会容忍度如 100 年一遇净损失 ≤X% 盈余。
- **NAIC RBC 动作层级**：No Action **>200%** / Company Action **150-200%** / Regulatory Action **100-150%** / Authorized Control **<100%** / Mandatory Control **<70%**。
- **可信度加权**：Bühlmann/Bühlmann-Straub；classical credibility 含最低门槛；频率/severity 趋势分离。


**115 Risk Parity 与组合构建**：
- **目标组合年化波动率 10-15%**；杠杆倍数 = 目标波动率 / 无杠杆组合波动率；每资产风险贡献须 **1/N ±0.5%**。
- **再平衡触发**：权重漂移超过目标 **10%**；或绝对 **±3%** / 相对 **±20%**；任一仓位超漂移带 **2 倍**即强制再平衡。
- **集中度红线**：单一个股权重 ≤3%；行业偏离基准 ±5%；年换手 <150-200%（>200% 疑似过度交易）。
- **风险分解**：分散良好组合系统性方差占 **85-95%**；单一因子贡献 **>40%** 总方差、或单一个股 >10% CCTR 即标记。
- **传统资产 Sharpe >2.0 需警惕过拟合**；资产数 >50 须用收缩/因子分解。


**116 Factor Crowding & Timing**：
- **估值价差处于历史 90 分位以上或 10 分位以下** = 估值极端；历史 unwind：2007 quant crisis 因子 **3 天回撤 ~25%**、2020 momentum crash **2 周 ~20%**。
- **因子 z-score 旋转阈值**：>+0.5σ 超配、<-0.5σ 低配，其余中性；因子收益序列需 **15-20 年**才够 regime 分析。
- **冗余检查**：因子对 **|ρ|>0.4** 视为潜在冗余；单因子贡献不超过总收益 60%；样本外 Sharpe 相对样本内衰减 **不超过 40-50%**，否则过拟合。
- **流动性调整平仓天数**：按 **10-20% ADV**（非 100%）估算；数据覆盖低于成分市值 80% 的因子不可靠。


**117 跨资产相关性与压力分散**：
- **压力 regime 阈值**：VIX >25 定义为压力期；假设不相关资产在压力下收敛到 **>0.6** 即"虚假分散器"。
- **滚动相关性偏离长期均值 >2σ** 标记为结构变化；分散化比率 = 加权平均波动/组合波动，越接近 **1.0** 说明分散失败。
- **Monte Carlo**：路径数默认 10,000、稳定尾部估计需 50,000+；99% CVaR 重跑不同随机种子漂移 **<2%** 才算收敛；输出 95% 与 99% 两个置信度。


**118 Pairs Trading & Event-Driven**：
- **Pairs**：协整检验 p<0.05 且在至少两个回看窗口（2 年与 5 年）成立；half-life **5-60 个交易日**；入场 **±1.5-2.5σ**、止损 **±3-4σ**；β 漂移 >5%/周重估；净成本后 Sharpe >1.0。
- **Event-driven**：年化收益 = (毛价差/现价) × (365/距交割天数)；**毛价差 <2× 持有成本 = 边际机会**；隐含完成概率 = 下行/(下行+上行)；敏感性：完成概率 ±10-20%、break price ±5-15%、延期 +30/+60/+90 天。
- **Market breadth**：A/D 比率 >2:1 强势、<0.5:1 弱势；90%+ 上涨成交量 = breadth thrust 历史看涨确认；**指数在高点 1% 以内而 A/D 背离持续 3+ 周 = 经典看空背离**。


**119 期权定价与尾部对冲**：
- **Vanilla**：二叉树美式期权须 **≥200 步**；MC **≥100,000 路径**；put-call parity 验证误差 ±0.01；两模型价差 >1% 需复查。
- **Exotic**：生产定价 10万-100万路径；MC 标准误 **<期权价格 1%**；压力测试 ±5 vol points、±20% spot、障碍移动 1-2%。
- **Protective put/collar**：情景 P&L 至少跑基准 / **+2σ 上行 / -2σ 下行** 三档 + IV 冲击；收益表按标的价格 **5% 间隔** 展开。
- **商品对冲**：base = 即期曲线；downside 价格跌 **25-40%** 持续 12 月；建议对冲比例：前 12 月 PDP 产量 **75%**、13-24 月 **50%**；**对冲有效性走廊 80-125%**（ASC 815/IFRS 9），超出即失败。


**120 Cap Rate 与房地产估值**：
- **退出 cap rate 相对进入通常扩大 25-75 bps**（标准持有期）；退出比进入紧需明确理由。
- **机构级资产相对 10Y 国债房地产风险溢价 150-300 bps**；build-up 之和与实际 cap rate 偏差 >25 bps 需解释。
- **Comps 须为 12-18 个月内同 MSA**；cap rate 敏感性 ±25/±50 bps。
- **NAV 滞后 >1 季度需时间调整；>6 个月 stale NAV 必须调整**；按行业/vintage 给折扣（office 折扣深于 industrial）。


**121 基建债务与 Project Finance**：
- **DSCR 阈值**：合约类资产 LLCR **≥1.15-1.25x**、merchant 类 **≥1.30-1.40x**；维护 DSCR 下限 **1.10-1.20x**；分配锁测试 DSCR ≥1.20x；DSRA 通常 **6 个月债务偿付**。
- **Mini-perm 通常 5-7 年**；现金 sweep 从软日期 **50%** 超额现金流升至硬日期 **75-100%**。
- **Sculpted 偿债**：每期主债使 DSCR=目标（如 **1.35x**）；level 偿债 DSCR 不低于 1.20x；LLCR ≥1.20-1.30x。
- **施工期**：LD 上限 **15-20% 合同价**；greenfield contingency **5-15%**；履约保函 **10-30%** EPC 价；延误场景 3/6/12 月、超支 10/20/30%。
- **收费公路价格弹性 -0.1 到 -0.4**、公交 -0.2 到 -0.5；**Greenfield ramp-up 第 1 年按预测 70-80%、3-5 年达稳定**。


**122 数字基建与社会基建**：
- **数据中心利用率 >85% 标记产能受限**；单一租户占收入 **>25%** 或低于投资级需标记；2015 年前风冷设施对 AI/ML 机柜密度可能需大改。
- **社会基建 availability payment**：DSCR lock-up **1.10-1.15x**、default **1.05x**；压力扣款 **5%/10%/15%** 基础付款；收入完全基于 facility readiness（无需求风险）。
- **基建基金条款**：core infra preferred return **6-8%**、value-add **8-10%**；carry 标准 **80/20 after pref**；GP commitment **2-5%**；基金期限 12-15+ 年、投资期 3-5 年、资产持有 7-15 年。


**123 可再生 P50/P90 与 PPA**：
- **衰减**：光伏 **0.4-0.5%/年**、风电 **0.1-0.2%/年**；P90/P50 比率：光伏 0.82-0.92、**风电 <0.85 需复查**。
- **容量因子基准**：美国公用事业光伏 **20-30%**、陆风 **25-45%**、海风 **40-55%**；偏离 NREL ATB >2 个百分点复查。
- **EBITDA margin**：光伏 75-85%、风电 65-80%；**min DSCR：P50 ≥1.30x、P90 ≥1.10x**（投资级 off-taker）。
- **BESS**：锂电容量衰减 **年 2-3%**；合约型 DSCR **1.30-1.50x**；资产寿命 20-30 年；EV/氢能 15-20 年。
- **Merchant tail 贡献杠杆股权 IRR 的 15-30%**；merchant 压力价 = 远期曲线 -20%；PPA 期限短于资产寿命时评估 merchant tail。


**124 油气 / Carbon / ARO**：
- **PV-10 标准折现率 10%**；PDP 折现 10-12%、PDNP 12-15%、PUD 15-20%+；**Arps b>2.0 物理上不合理**；非常规终期递减 5-8%/年；PDP R/P 比 >15 年或 <3 年需复查。
- **ARO**：油田服务成本通胀通常 2-3%/年；成本估计早于 2 年需重估；**ARO 现值超过收购价/NAV 10% 即为重大风险项**。
- **Carbon credit**：自然类项目 buffer pool 扣减 **10-40%**；brokerage 5-15%；MRV 周期 3-5 年；开发到首次签发 J-curve 2-4 年；敏感性：碳价 ±30%、签发量 ±20%。
- **碳价情景**：$50 / $100 / $150 per tCO2e；至少审查 Scope 3 的 6 类（Cat 1/2/3/4/11/15）；PCAF 数据质量分 1-5。


**125 商品周期与农地**：
- **商品对冲**：前 12 月 PDP 产量 **75%**、13-24 月 **50%**；价格跌破现金流/债务/经济盈亏平衡超过 **连续两个季度**即标记。
- **Days-of-supply = 库存/日消费**，对比 5 年季节性区间；**backwardation = 现货紧缺、contango = 供应充裕**；平衡表须算术闭合：产量-消费=库存变化±净贸易。
- **林地 5-8% real、农地 6-10%**；林地持有 10-15 年、农业 7-12 年；下行压力：商品价跌 30%、大火/干旱。
- **Strip/tail 交易**：目标 IRR **15-25%**；strip 相对 NAV 折扣 **10-30%**；退出时点概率加权 60% base / 25% downside / 15% upside；单一资产占剩余 NAV >30% 集中度红线。


**126 学习科学（SM-2 / Retrieval / Deliberate Practice）**：
- **SM-2**：Ease Factor 起 2.5、floor 1.3；间隔序列 **1d → 6d → 15d → 38d → 94d**；新卡 ≤20/天；leech flag after >4 failed resets。
- **Ebbinghaus R1-R6**：same day / +1d / +3d / +7d / +14d / 考前 1 天；>50% 掌握触发 0.3 时间缩减；6:1 rest-day ratio。
- **Retrieval practice**：quiz <70% 进 review queue、≥70% advance；永远先 2 个 warm-up retrieval questions 再上新内容。
- **Deliberate practice**：**100 reps/skill**；1-7 天/rep block；4-8 周到目标；每个 rep isolate 一个 weak sub-skill + 即时反馈 + 修正。
- **Interleaving split**：**60% current / 30% recent / 10% old**；test case mix 60% normal / 30% edge / 10% error。

## 对应自检条目

> 下列清单与上方延伸武器一一对应；仅在任务落入对应场景时逐条核对，常规行业调研不查。

- [ ] VC 软筛是否按 8 维加权（Team 25%/Market 20%/…/Risk 2%）出 PASS/CONDITIONAL/DECLINE，而非凭感觉
- [ ] term sheet 是否过了条款级红线（清算优先权 1x non-participating、broad-based 反稀释、post-money 期权池、董事会席位）
- [ ] 创始人协议是否覆盖反向 vesting+cliff、double trigger、83(b) 30 天死线、good/bad leaver、buy-sell 警示；选 VC 前是否做了 4 维契合反向尽调
- [ ] SaaS 健康度是否过了资本效率 benchmark（Rule of 40、Magic Number 0.75、NRR>110%、Burn Multiple<2.0、runway 12/6 月阈值）
- [ ] 谈判是否算了权力指数 25 分、是否给了 MESO 三方案、是否无免费让步；融资 pitch 是否过了 10 发子弹 + 6 VC persona；是否识别了董事会 12 种 coup move 信号
- [ ] 有灵活性的项目是否算了扩张 NPV = 静态 NPV + 期权价值，期权价值>0 但静态 NPV<0 时是否判"推迟而非放弃"
- [ ] 高风险功能上线前是否过了 DPIA（EDPB 9 条≥2 触发、L×S 20-25/12-19/6-11 分档），风险接受是否遵守"成本不能进入风险接受"，控制层级是否按本质安全>防护>信息排序
- [ ] 新功能/新流程是否用 STPA 4 类 UCA + Expect-the-Unexpected 8 类失败双 pass 穷举，结尾是否避免了"现在安全了"的虚假安全感
- [ ] 出海/接企业客户是否对照了 GDPR/HIPAA/SOC2/SOX/EU AI Act/NIST 门槛（Art.22 人工复核、18 标识符、Type2 6-12 月证据、EU AI Act 7%/3%/1% 罚则与 10²³/10²⁵ FLOP 阈值、漂移>5% 告警）
- [ ] 合同 review 是否每条打 1-10 分、是否猎了 6 类隐藏陷阱、是否汇总了 worst-case 财务敞口；中国营销文案是否过了四阶段流水线 + 政治一票否决
- [ ] 大额投入是否算了仓位工程：单笔风险 ≤1%（绝不超 2%）、组合热度 ≤6-8%、集中度单仓 ≤10-15%/单行业 ≤30-40%、最优持仓 15-30 个
- [ ] 是否预设了回撤五级熔断（0-5/5-10/10-15/15-20/>20%）、连亏 3/5/7 笔降级、日亏 -2/-3/-5% 停手线；出手是否要求 2R 盈亏比、利润因子 ≥1.5
- [ ] 组合再平衡是否只在漂移 >2% 且效用改善 > 往返成本时才动；回测 Sharpe >2.0 是否反向警报过拟合；下行风险是否算了 VaR 三法 + CVaR + 5 个历史危机剧本压力测试
- [ ] 二元事件（审批/诉讼/融资）是否算了隐含成功率 = 下行/(下行+上行) 对比自估 edge，毛利差 <2×持有成本是否直接弃
- [ ] 多因子打分是否给了权重表 + 0-100 分档直接映射仓位百分比，大盘/环境开关是否一票否决（M=0 空仓）
- [ ] 是否先定总敞口天花板再选项目，三态闸门（可开仓/只减不加/现金优先）是否明确，数据缺失维度是否降置信度而非手动折入
- [ ] 多信号复合打分是否固定权重 + 近度指数衰减（12h 半衰期）+ 极端读数反向；信号放行是否过 6 阶段 + 置信度 40/60/70 三档，是否用 Benford's Law 查数据造假
- [ ] HR 决策是否过了绩效强制分布（5-10/20-25/50-60/10-15/2-5%）、管理幅度 5-8、股权按阶段表、留任风险 6-18 分（14+ 七日 CEO 介入）
- [ ] 招聘是否过了漏斗 benchmark、评分卡独立打分后 debrief、Unsell Email、Reference check > 面试；反馈是否用 GAIN 四段 + WWW 行动清晰度；晋升是否提前备了 Brag Doc + champion ammo
- [ ] OKR 是否单季 1 目标 + 1-Step Proximity + 绝对量而非转化率；会议是否做了 Annie Duke 分离（discuss/discover/decide）+ Note-and-Vote + 会前五维干系人画像
- [ ] 深度工作是否保护了 90 分钟最小块（23 分钟中断成本），角色深度工作比例是否匹配（IC 40-60%/Manager 20-30%），日上限 3-4h；产品评审是否分 P-Strat/P0/P1/P2 + Murder Board 外部猛攻
- [ ] 技术债审计是否按"最大文件 × 最常改动文件"交集采样，god file >500 LOC 是否记 finding，是否强制写了"看起来烂但其实没事"节；长注释解释 why 是否已触发 ADR
- [ ] 微服务拆分是否遵守 1 context ≤1 service、5 service 前不上 mesh、先上追踪再抽服务、Strangler Fig 回滚触发线
- [ ] API breaking 判定是否默认保守（新增 enum/改默认 page_size/收紧校验 = breaking），同版在架 ≤2，deprecation T-30/T-7/100req/day 升级线
- [ ] 监控是否配了饱和度硬阈值（CPU 80%/mem 85%/conn pool 75%）+ 错误率分级（5xx 1% P2/5% P1）+ 至少一个业务指标 alert；on-call escalate 是否 30min/1h/1h EM，rollback 命令是否真跑过
- [ ] 性能优化是否设了停手线（<5% 噪声即停、>1天省<20% defer），profile 是否看 cum 不看 flat，Amdahl 封顶是否算过
- [ ] 慢乱系统修复是否先 pin behavior + baseline，顺序是否按 算法→缓存→队列→副本→shard，Optimization Ledger 是否带 before/after
- [ ] 缓存是否命中率<80% 就重审、必带 TTL、stampede 锁；resilience 是否 retry 只在一层、内层 timeout<外层、一个依赖一个 circuit；healthcheck 是否浅、没诊断前是否没 reboot/scale
- [ ] 推荐系统是否六阶段 pipeline（Source→Hydrator→Filter→Scorer→Selector→SideEffect）、在线延迟 100-300ms、需要频繁调参是否选了多动作预测；Hook 习惯模型四步是否设计了内部 trigger；渠道衰减定律是否在当前渠道还好用时测下一个
- [ ] SPA 条款是否过了 warranty 7 年/fundamental、basket tipping vs non-tipping、tax indemnity uncapped、long-stop date 写死；MAC 是否按 IBP v Tyson "threaten long-term earnings" 标准、卖方是否争了 6 类排除项
- [ ] 广告 ROAS 是否用了 break-even = 1/contribution margin（不是 4×）、discounted payback 是否算了 retention 调整；保险 deductible 是否算了 break-even years<3 提额、umbrella 是否 $500k 可查封净资产触发
- [ ] 气候合同是否用 shall（不是 should）、嵌在 core obligations；CSRD 阈值 2-of-3（>250 emp/€40M/€20M）是否过，Scope 3 全 15 类是否报，2028 转 reasonable assurance 是否排期
- [ ] Tech 合同是否过了 14 红旗文本模式 + 5 AI dealbreaker；谈判是否带了 3-position 矩阵（liability 6-12mo/12mo/€10M+、SLA 99.5/99.9/99.95、ETF 75/50/25%）；NDA perpetual confidentiality 是否反写
- [ ] 供应商尽调是否 3 阶段时长（1-2天/1-2周/3-5天）、6 维加权（Compliance 30%/Op 25%/Fin 20%/Sec 15%）、€5M 保险下限、DORA 3-6 月替换窗口；法律风险 S×L 1-25 分档是否过了外部律师 5 类强制触发
- [ ] 危机 24h 内是否做了四框架各 2 分钟（Utilitarian/Deontological/Care/Justice）+ 四象限立即义务（Notify/Stop/Preserve/Decide），是否先 24h 后长期策略
- [ ] 晋升阶梯是否按时间视野 by level（IC=sprint→quarter、VP=1-2 季度→3 年）、IC 比例 60-70%→20%、60-90 天不重组；Stage router 是否按 $100K MRR/10 人/18% activation 判 growth vs scaling
- [ ] 兵棋资源分配是否跑了五维 rubric（0-10）+ Tier 映射（0-3/4-6/7-8/9-10）；Monte Carlo N≤25；Context budget 分档
- [ ] 航天 mass margin 是否按阶梯（Concept 30%/Phase A 20%/B 15%/C 10%/Ready 5%）；火星 26 个月窗口 C3=8.7 vs 12.5；可复用花 20-30% 推进剂、>10 次/年才摊销；eVTOL EWF<0.55 + 300 Wh/kg
- [ ] TRL 里程碑数（3→4=1-2、4→5=2-3、5→6=2-3、6→7=1-2）；OT cost-share Path C performer 33.3%；learning curve 95% Crawford；primes 加权 Mission 35/Technical 25/Cost 20/Schedule 15；make/buy 线 >20% 部件自己造
- [ ] Edge threshold 是否按场景分档（pred markets 5-10%/sports 3-5%/high conviction 8-15%）；Kelly 1/4-1/2；extremizing 1.3x；live vig 6-12%；最后 10% 时间不打 live；cash out 几乎总 NO
- [ ] 临床决策是否对了阈值：ACS HEART 0-3/4-6/7-10、hs-cTn <5 ng/L 出院；卒中 4.5h 窗 + SBP<185/110；房颤 CHA2DS2-VASc 男≥2/女≥3；心衰 SBP≥100/HR≥60/K≤5.0 启动；脓毒症 30 mL/kg + qSOFA≥2
- [ ] 预防分层是否对：Padua≥4/Caprini≥5；高血压 Stage 1 + ASCVD≥10% 用药；COPD 嗜酸≥300/µL 加 ICS；宫颈癌 CIN3+≥4% 阴道镜；ER≥1%、HER2 0/1+/3+/2+ FISH
- [ ] 法律 pre-trial 是否输出胜诉概率×Low/Mid/High×比较过失→推荐和解区间；损害乘数 1.5-2/2-3/3-5×；per diem $200-400/$100-200/$50-100；比较过失 50/51% 挡；Lodestar=小时×费率；TRID Zero vs 10% 累计
- [ ] 保险精算：AVE 连续 2 年偏 >5%；CAT 10K/50K/100K 年目录；RBC >200/150-200/100-150/<100/<70% 五档；Bühlmann 可信度加权
- [ ] Risk parity：目标波动 10-15%；每资产风险贡献 1/N±0.5%；权重漂移 >10% 再平衡；单股权重 ≤3%；行业偏离 ±5%；系统性方差 85-95%；单因子 >40% 总方差红线
- [ ] Factor crowding：估值价差 90/10 分位极端；2007 quant 3 天 -25%；z-score ±0.5σ 旋转；|ρ|>0.4 冗余；样本外 Sharpe 衰减 <40-50%
- [ ] 跨资产压力：VIX>25 压力期；不相关资产压力下 >0.6 = 虚假分散；分散化比率接近 1.0 = 分散失败；Monte Carlo 50k+ 路径、99% CVaR 漂移 <2%
- [ ] Pairs：协整 p<0.05 两窗口、half-life 5-60 天、入场 ±1.5-2.5σ、止损 ±3-4σ、净成本后 Sharpe>1.0；Event：毛价差 <2× 持有成本 = 边际；Breadth A/D >2:1/<0.5:1、指数高点 1% 内 + A/D 背离 3+ 周看空
- [ ] 期权：二叉树 ≥200 步、MC ≥100k 路径；Protective put 跑基准/+2σ/-2σ + IV 冲击；商品对冲前 12 月 75%、13-24 月 50%；对冲有效性走廊 80-125%
- [ ] Cap rate：退出比进入扩大 25-75 bps；机构相对 10Y 国债溢价 150-300 bps；comps 12-18 月内同 MSA；NAV 滞后 >6 月必须调整
- [ ] 基建债务：合约 LLCR≥1.15-1.25x、merchant≥1.30-1.40x；DSRA 6 个月；mini-perm 5-7 年；sculpted DSCR 1.35x；LD 上限 15-20%；Greenfield ramp-up 第 1 年 70-80%、3-5 年稳定
- [ ] 数字基建：数据中心利用率 >85% 产能受限；单租户 >25% 收入标记；社会基建 DSCR lock-up 1.10-1.15x；基建基金 core pref 6-8%、carry 80/20 after pref、GP commitment 2-5%
- [ ] 可再生：光伏衰减 0.4-0.5%/年、风电 0.1-0.2%；P90/P50 风电 <85% 复查；容量因子光伏 20-30%/陆风 25-45%/海风 40-55%；min DSCR P50≥1.30x/P90≥1.10x；BESS 衰减 2-3%/年
- [ ] 油气：PV-10 折现 10%；PDP 10-12/PDNP 12-15/PUD 15-20%+；Arps b>2.0 物理不合理；ARO>NAV 10% 重大；Carbon buffer 10-40%、brokerage 5-15%；碳价情景 $50/$100/$150
- [ ] 商品：前 12 月 PDP 75%、13-24 月 50%；跌破现金流盈亏平衡连续 2 季度标记；Days-of-supply vs 5 年季节性；林地 5-8% real、农地 6-10%；Strip/tail NAV 折扣 10-30%、目标 IRR 15-25%
- [ ] 学习：SM-2 Ease 2.5 floor 1.3、间隔 1d→6d→15d→38d→94d、新卡 ≤20/天；Retrieval <70% review、≥70% advance；Deliberate practice 100 reps/skill；Interleaving 60/30/10
