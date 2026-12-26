#!/usr/bin/env python3
"""SKILL.md 结构守卫：防止主文件再度膨胀、引用悬空、frontmatter 不合规。

用法（仓库根目录）：python scripts/check_skill_structure.py
退出码 0 = 通过；非 0 = 失败并打印中文原因。
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "SKILL.md")
# 主文件字符上限（当前约 1.76 万）。超出说明详细内容回流，Agent 加载时可能被截断。
LIMIT = 24000


def main() -> int:
    problems = []
    s = open(SKILL, encoding="utf-8").read()

    if len(s) > LIMIT:
        problems.append(
            f"SKILL.md 共 {len(s)} 字符，超过上限 {LIMIT}；请把详细内容移入 references/，主文件只留主线骨架"
        )

    if not s.startswith("---"):
        problems.append("SKILL.md 缺少 frontmatter（应以 --- 开头）")
        fm = ""
    else:
        fm = s.split("---", 2)[1]

    def field(key: str) -> str:
        m = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
        return m.group(1).strip() if m else ""

    name = field("name")
    if not name:
        problems.append("frontmatter 缺少 name")
    elif name != os.path.basename(ROOT):
        problems.append(f"name「{name}」与目录名「{os.path.basename(ROOT)}」不一致")

    desc = field("description")
    if not desc:
        problems.append("frontmatter 缺少 description")
    elif len(desc) > 1024:
        problems.append(f"description 共 {len(desc)} 字符，超过规范上限 1024")

    for key in ("license", "metadata"):
        if not re.search(rf"^{key}:", fm, re.M):
            problems.append(f"frontmatter 缺少 {key}")

    refs = sorted(set(re.findall(r"references/[a-z-]+\.md", s)))
    missing = [r for r in refs if not os.path.isfile(os.path.join(ROOT, r))]
    if missing:
        problems.append(f"SKILL.md 引用了不存在的文件：{missing}")

    if problems:
        print("SKILL.md 结构检查未通过：")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"OK：SKILL.md {len(s)} 字符，{len(refs)} 个参考册引用全部可达")
    return 0


if __name__ == "__main__":
    sys.exit(main())
