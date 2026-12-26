# 提升曝光的操作清单

> 仓库已于 2026-12-26 推送并公开。按此顺序执行。核心判断：**星星是爆发式来的，同一天集中多渠道发布，比分散一个月更有效**——短期集中增长才会触发 GitHub Trending。

## 第一步：仓库设置（5 分钟，决定能否被搜到）

进入仓库 **Settings → General**：

| 项目 | 填写内容 |
|---|---|
| Description | 见 `docs/TOPICS.md` |
| Topics | 14 个（已设置） |
| Social preview | 手动上传英文版 `docs/social-preview.png`（1280×640）；中文平台分享配图用 `docs/social-preview.zh.png` |

这一步不做，后面所有分发都会打折——访客点进来看到的是默认灰块和空简介。

## 第二步：集中发布（选 3–4 个渠道，同一天发完）

各平台专用稿在 `docs/posts/`，可直接复制。发帖需要登录你自己的账号，这一步无法代劳。

| 渠道 | 适配度 | 说明 |
|---|---|---|
| **掘金** | ★★★★★ | 中文技术社区主力，发布文直接可用 |
| **V2EX** | ★★★★★ | `/create` 节点或 `/share`，标题写痛点不写技术栈 |
| **少数派** | ★★★★ | 偏工具与方法论，需投稿审核 |
| **知乎** | ★★★★ | 以"如何让 AI 做出能用的行业分析"提问自答 |
| **X / Twitter** | ★★★ | 配 GIF 或封面图，一句话 + 链接 |
| **Hacker News** | ★★★ | Show HN，英文标题，需英文介绍 |
| **Product Hunt** | ★★ | 偏终端产品，Skill 类目效果一般 |
| **Reddit** | ★★★★ | r/ClaudeAI、r/LLMDevs 等；读版规，别硬广 |
| **daily.dev** | ★★★★ | 技术资讯聚合，被收录后持续带流量 |

> 英文渠道现在可以发了——仓库已有英文 README（`README.md`），中文版在 `README.zh.md`。有研究对 552 个中国开源项目做过对照：**有英文 README 的平均 1197 星，没有的 471 星**，差异统计显著。这是目前性价比最高的一步。

| 平台 | 稿件 | 发帖前的硬性条件 |
|---|---|---|
| 掘金 | `docs/posts/juejin.md` | 无；同一篇只投一次 |
| V2EX | `docs/posts/v2ex.md` | 账号需达到该节点的发帖门槛 |
| 知乎 | `docs/posts/zhihu.md` | 自问自答 |
| Reddit | `docs/posts/reddit-en.md` | r/ClaudeAI 要求账号 karma 高于 50；第一句说明是自己做的、免费 |
| Hacker News | `docs/posts/hackernews-en.md` | 标题以 Show HN 开头且不超过 80 字符；不要请人点赞 |
| X | `docs/posts/x-zh.md`、`x-en.md` | 无 |

**长文底稿**：`docs/launch-post.md`（约 1800 字）。

**标题写法**：讲问题，不讲技术栈。

- 好：`为什么我把行业调研做成了一个 Agent Skill`
- 好：`AI 写的行业报告，为什么看完还是不知道该不该做`
- 差：`一个基于 Python 的行业调研工具库`

## 第三步：提交 awesome 列表（等有用户之后再做）

| 列表 | 现行规则 | 现在能不能提 |
|---|---|---|
| VoltAgent/awesome-agent-skills | 通过 PR 收录，标题写 `Add skill: author/skill-name`，描述不超过 10 个英文单词。**规范里明确写着：刚创建、尚无真实用户的新 skill 不收** | 暂不提交。等仓库积累一批 Star 和 Issue 后再提 |
| 其他 awesome 列表 | 各自规则不同，提交前先读对方的 CONTRIBUTING.md | 同上 |

提交前先确认对方的最新要求，列表规则会变。

## 第四步：让生态能索引到

- [x] 已验证：`npx skills add ccjjqq1211/industry-research-deep-dive --list` 能发现该 Skill，非交互安装成功且文件完整（2026-12-26）
- [x] README 已把这一条命令列为首选安装方式
- [ ] skills.sh 目录站是否收录、如何申请，没有查到官方的申请入口；目录站的收录规则以其官方说明为准

## 第五步：维护信号（影响访客是否敢用）

访客会看"这个项目还有人维护吗"。推送后：

- [x] `v1.2.0` Release 已发布（2026-12-26）
- 给 2–3 个 Issue 打 `good first issue` 标签；
- 前两周内对 Issue/PR 保持响应。

## 什么不要做

- **不要买星星、不要互刷**：GitHub 明确禁止，且虚假星星会带来短暂提升后的长期损害；
- **不要一次发十几个渠道然后消失**：发布后前几小时的互动最关键，要留在评论区回答问题；
- **不要只丢链接**：没有上下文的裸链接，转化率极低。

## 衡量什么

不要只盯 Star 数。GitHub 的 **Insights → Traffic** 只保留 14 天，建议每周记录：

- 访客数（Unique visitors）
- Clone 次数
- Star 增量
- Issue / PR 数量

如果访客多但 Star 少，说明 README 首屏有问题；如果 Star 多但 Clone 少，说明安装路径太复杂。
