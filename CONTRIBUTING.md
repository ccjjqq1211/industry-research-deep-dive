# 贡献指南

感谢你愿意改进这个 Skill。以下约定能让 PR 更快被合并。

## 开发环境

```bash
git clone https://github.com/ccjjqq1211/industry-research-deep-dive.git
cd industry-research-deep-dive
pip install -r scripts/requirements.txt

# 回归 1：重新生成 8 张示例图，确认字体与出图正常
python scripts/generate_report_template.py

# 回归 2：端到端示例，确认 8 图 + Word 报告 + 质量闸门全链路正常
python examples/end_to_end_demo.py

# 回归 3：SKILL.md 结构检查（体积上限、frontmatter、参考册引用不悬空）
python scripts/check_skill_structure.py
```

修改 `SKILL.md` 时请遵守分层原则：主文件只放每次都要执行的流程与判断规则，详细条目放进 `references/` 并在第五节的加载表中登记；`check_skill_structure.py` 会在主文件超过 24,000 字符或引用了不存在的参考册时报错。

要求 Python 3.8+。修改 `scripts/` 下脚本后，请务必执行一次上述回归命令，确认 `scripts/skill_examples/` 下 8 张图全部生成且中文无方块。

## 可以贡献什么

| 类型 | 说明 | 注意事项 |
|---|---|---|
| 行业指标库 | 在 `references/indicators.md` 补充分行业预警线 | 每条指标须注明口径与来源类型，不写无出处的阈值 |
| 图表类型 | 在 `generate_report_template.py` 新增 `chart_*` 函数 | 必须带中文入参校验，并同步更新 `script-api.md` 与 README 表格 |
| 框架与边界 | 在 `references/framework.md` 补充适用边界或反例 | 明确写出"何时不适用"，避免框架被滥用 |
| 报告骨架 | 改进 `references/report-outline.md` | 保持三档路由清晰，不把深度版内容塞进紧凑版 |
| 使用示例 | 在 `references/examples.md` 增加真实场景 | 数据须为可公开的示例或已脱敏，不得包含未授权的商业信息 |

## 代码规范

- 所有公开函数保留中文 docstring，首行说明用途。
- 入参校验抛出中文 `ValueError`，提示语需说明"错在哪、怎么改"。
- 不引入 `requirements.txt` 之外的重依赖；如确需新增，先在 Issue 中说明理由。
- 保持 `SKILL.md` frontmatter 仅含规范字段，`name` 必须与目录名一致。

## 内容红线

- 不提交任何真实企业的未公开经营数据、未授权的商业信息或个人隐私。
- 示例中的市场数字须标注来源，或明确写为"示例数据"。
- 不新增无法验证的阈值、指标或"行业常识"。

## 提交流程

1. Fork 并创建特性分支（如 `feat/xxx` 或 `docs/xxx`）；
2. 提交信息使用 Conventional Commits 风格（`feat:` / `fix:` / `docs:` / `refactor:`）；
3. 确认回归命令通过、无 `__pycache__` 或 `.pyc` 混入；
4. 发起 PR，说明改动动机、影响范围与验证方式。

## 报告问题

提 Issue 时请尽量包含：使用的 Agent 与版本、触发任务描述、实际输出与期望输出的差异、相关日志或截图。涉及出图问题时，请附上生成的图片。
