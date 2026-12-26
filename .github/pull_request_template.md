## 改动类型

- [ ] 新增图表类型（`chart_*`）
- [ ] 新增/修改行业指标（`references/indicators.md`）
- [ ] 框架与适用边界（`references/framework.md`）
- [ ] 报告骨架（`references/report-outline.md`）
- [ ] 文档改进
- [ ] 其他

## 改动动机

## 影响范围

## 验证方式

```bash
python scripts/generate_report_template.py   # 8 张示例图
python examples/end_to_end_demo.py           # 端到端示例 + 闸门
```

- [ ] 上述回归命令已通过
- [ ] 已同步更新 `references/script-api.md` 与 README 中的函数表格
- [ ] 无 `__pycache__` / `.pyc` / 备份文件混入
