# Reddit 发布稿（英文）

**版块**：r/ClaudeAI（主）或 r/ClaudeCode。两个版块不要同一天发同一个帖子。

**发帖前先确认**：

- r/ClaudeAI 要求发帖账号 karma 高于 50，否则发不出来。
- 用文字帖，不要只发链接。
- 第一句就要说明这是你自己做的项目，免费开源。

**标题**：

I was tired of AI industry reports that never say "don't do it", so I wrote a skill that forces a verdict

**正文**：

---

I built this myself, it's free and open source (MIT). I'm sharing it because the underlying rules might be useful even if you never install the skill.

**The problem.** When I ask an AI to evaluate a market, I get PESTEL, Porter's Five Forces and a SWOT, ending with "the market is large and promising." It never tells me whether to enter.

**What I changed.** I turned my own review checklist into an Agent Skill that has to end with one of three verdicts: GO, CONDITIONAL GO, or NO-GO. Three rules do most of the work:

1. **Evidence level caps the verdict.** If all I have is hearsay (L1), the answer can't be GO no matter how good the analysis looks. GO requires having seen real users pay (L3).
2. **Every number must be traceable.** It needs source, document, date and location. Anything missing gets marked "unverified" instead of filled in with a plausible figure. If more than 30% of the numbers in a section are unverified, the section goes back for more research.
3. **Kill criteria are relative to a baseline.** "Quit if we don't have 100 customers in three months" is a guess. Record the current conversion rate first, then write "stop if conversion drops 50% against baseline for four weeks."

**What's in the box.** Three report formats (a quick scan, a full deep dive, and a short feasibility memo), 8 chart types and a Word report builder with a machine check before delivery. Output is Chinese-first, since that's the market I work in, but the method is language-agnostic.

**What it doesn't do.** It doesn't browse the web or fetch data. Your agent has to find the numbers. The skill handles how to judge, write and avoid making things up.

There's a runnable example that produces 8 charts and a 7-page report from one command.

Install: `npx skills add ccjjqq1211/industry-research-deep-dive`

Repo: https://github.com/ccjjqq1211/industry-research-deep-dive

I'd especially like criticism of the evidence-level rule. It feels right to me, but I'm unsure whether it's too strict for early-stage ideas.
