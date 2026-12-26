# 决策武器库（按需加载）

> 本册是从 `SKILL.md` 剥离的详细决策武器，共 93 条（编号武器 59–167，以及补充武器 ㉒–㊿）。
> **加载规则**：常规行业调研不要通读本册。只有当任务明确涉及对应场景时，按下表定位后只读该条。
> 主线判决流程（⓪ 证据闸门 → ①-⑩ 判决）保留在 `SKILL.md`，不在本册。

## 索引

| 编号 | 武器 | 适用场景 |
|---|---|---|
| 59 | Cost-Benefit 双 NPV（HM Treasury Green Book 血统） | 财务测算 |
| 60 | 路线图与节奏（Planning Cadence） | 通用决策 |
| 61 | ADR 决策留痕（Architecture Decision Record） | 组织与流程 |
| 62 | 高风险决策角色归属（SPADE/RAPID/Eigenquestion） | 组织与流程 |
| 63 | 双层决策记忆（Decision-logger） | 组织与流程 |
| 64 | 复合危机 war room（级联推演） | 通用决策 |
| 65 | 公司健康 8 维红绿灯 | 通用决策 |
| 76 | 工程版 Build vs Buy | 通用决策 |
| 78 | 病毒增长工程（K-factor + 回路 + 网络效应） | 增长运营 |
| 79 | Cohort 留存地板与 Activation | 增长运营 |
| 80 | 客户健康分与续费时间线 | 通用决策 |
| 81 | C 端订阅全链路 | 通用决策 |
| 83 | AI 防幻觉工程 | 通用决策 |
| 84 | AI Eval 铁律 | 通用决策 |
| 85 | 报表质量红旗（Forensic Accounting） | 通用决策 |
| 86 | 跨行业 metric swap + 财务 DD | 财务测算 |
| 89 | 财务模型稳健性 | 财务测算 |
| 90 | 商标与版权 IP | 通用决策 |
| 95 | 决策可逆性与机会成本 | 组织与流程 |
| 97 | 阈值设定与元认知 | 通用决策 |
| 98 | 12 陪审员红队与失败模式库 | 通用决策 |
| 99 | Outside View / Planning Fallacy / 过度自信校准 | 通用决策 |
| 100 | Loss Aversion / Choice Architecture / Fogg B=MAP | 通用决策 |
| 101 | Lollapalooza / Munger 逆向 / 能力圈 | 通用决策 |
| 102 | Premortem 基准失败率表 | 风险管理 |
| 103 | 反馈干预的反效果 | 通用决策 |
| 104 | 多模型辩论 / Devil's Advocate / 选项概率带 | 通用决策 |
| 106 | 历史类比纪律 | 通用决策 |
| 107 | 博弈论形式化工具 | 通用决策 |
| 127 | 用户研究样本量与 JTBD | 通用决策 |
| 128 | A/B 进阶与因果推断 | 通用决策 |
| 129 | 创业验证 Playbook | 需求验证 |
| 130 | 事故 Postmortem 纪律 | 组织与流程 |
| 131 | 库存与 EOQ | 通用决策 |
| 132 | TOC 五步法与 DBR | 通用决策 |
| 133 | 精益与 SPC | 通用决策 |
| 134 | 多准则决策（AHP/TOPSIS/EVM/Decision Tree） | 组织与流程 |
| 135 | 公共政策与项目评估 | 通用决策 |
| 136 | OKR 与 Decision Journal | 通用决策 |
| 137 | 引用四要素强制 + 跨章可追溯 | 通用决策 |
| 138 | 口径三问（市场规模必问） | 通用决策 |
| 139 | TAM/SAM/SOM 下钻到"谁付钱+单位经济全链" | 通用决策 |
| 140 | 竞品矩阵六维（不能只列两个直接对手） | 通用决策 |
| 141 | FMEA 评分锚定（不拍脑袋） | 通用决策 |
| 142 | 红队/多模型辩论必须挂外部证据 | 通用决策 |
| 143 | 执行计划工作量校正 + 渠道可行性先验 | 通用决策 |
| 144 | Kill Criteria 必须加成本上限（不只看指标） | 风险管理 |
| 145 | Decision Journal Brier 校准 | 通用决策 |
| 146 | 证据未到齐不能给 GO——执行摘要与正文口径必须一致 | 通用决策 |
| 147 | 评分工具必须先声明是"排序"还是"阈值"，不能混用 | 通用决策 |
| 148 | 单位经济必须有统一模型，保守/天花板数字可互相校验 | 通用决策 |
| 149 | 跨行业类比必须声明可比性条件，不能用 A 行业失败率否定 B 行业 | 通用决策 |
| 150 | 合作类项目必须前置书面框架（MOU/数据授权/账号归属） | 通用决策 |
| 151 | Kill Criteria 必须用相对 baseline 的提升，不能拍脑袋绝对值 | 风险管理 |
| 152 | 验证漏斗必须多级递进，不能一步跳 | 需求验证 |
| 153 | 图表数值标签精度纪律（标签失真=图在说谎） | 通用决策 |
| 154 | 坐标轴与顶点标签余量纪律（防裁切/防重叠） | 通用决策 |
| 155 | 财务结论必须用概率加权期望值，不能把单情景收益当预期回报 | 财务测算 |
| 156 | 成本与现金流必须做成完整模板，不能只列分润/销售收入 | 财务测算 |
| 157 | 关键经营假设必须配敏感性表，单点假设不可信 | 通用决策 |
| 158 | 付费意愿必须前置一手验证；上架/试用后用漏斗区分"没流量"还是"没需求" | 需求验证 |
| 159 | Kill 与验证必须有统计功效；外部风险配监测指标、频率与触发阈值 | 需求验证 |
| 160 | 知识产权与合规条款必须单独成节，不能并进 MOU 一句话带过 | 通用决策 |
| 161 | 每笔收益必须反推所需客户/单量并对照渠道现实，冲突即收益表不可信 | 通用决策 |
| 162 | 财务测算必须走端到端主线，不能只给收入或只给单位经济 | 财务测算 |
| 163 | 收入必须走收入桥逐层拆解，不能直接给一个年收入数字 | 商业模型 |
| 164 | 成本必须五类分类并算清毛利层级，人力成本不得漏项 | 通用决策 |
| 165 | 必须算盈亏平衡点并对照 SOM 现实，超出可触达范围即模型不成立 | 财务测算 |
| 166 | 现金流与跑道必须单列，纸面盈利不等于活得下去 | 财务测算 |
| 167 | 先判商业模式再套财务口径，五类模式不可混用 | 财务测算 |

| ㉒ | 资本配置纪律（NPV/IRR/Build-vs-Buy） | 补充决策工具 |
| ㉔ | PMF 40% 阈值 + 留存曲线形状诊断 | 补充决策工具 |
| ㉕ | Mom Test 客户访谈三铁律 + 成功标准 | 补充决策工具 |
| ㉖ | 定价工程（Good-Better-Best + Van Westendorp + 折扣纪律） | 补充决策工具 |
| ㉗ | GTM 模式选择 + 企业单健康度 | 补充决策工具 |
| ㉘ | 销售运营 benchmark | 补充决策工具 |
| ㉙ | 流失/扩张运营 playbook | 补充决策工具 |
| ㉚ | 定位语句 + Win/Loss 触发线 | 补充决策工具 |
| ㉛ | 实验纪律（A/B 测试 + 2 周循环） | 补充决策工具 |
| ㉜ | 竞品分析证据三层纪律 | 补充决策工具 |
| ㉝ | 董事会沟通纪律 + 坏消息预通报 | 补充决策工具 |
| ㉞ | Moat 量化 + Opportunity vs Startup 双分 + 矛盾检测器 | 补充决策工具 |
| ㉟ | Musk 五步 + Grove TRM + Bezos 70% | 补充决策工具 |
| ㊱ | 风险登记册 5×5 + PESTEL 外扫 + Act/Watch 40/60 | 补充决策工具 |
| ㊲ | 咨询三招：Issue Tree + MECE + 金字塔原理 | 补充决策工具 |
| ㊳ | 组合优先级打分刻度（RICE/WSJF/ICE/MoSCoW/三地平线） | 补充决策工具 |
| ㊴ | 多假设贝叶斯更新（CPS 鉴别诊断轮） | 补充决策工具 |
| ㊵ | 双盲跑与信号验收（Diogenes + Diagnostic Accuracy） | 补充决策工具 |
| ㊶ | 样本量与多重比较防线 | 补充决策工具 |
| ㊷ | 军事情报 tradecraft（OODA + ACH + PHIA） | 补充决策工具 |
| ㊸ | 博弈论与多步推演 | 补充决策工具 |
| ㊾ | EV 决策树纪律 | 补充决策工具 |
| ㊿ | 框架证据分级元警示 | 补充决策工具 |

---

## 武器正文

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

---

## 补充武器（编号 ㉒–㊿）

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
