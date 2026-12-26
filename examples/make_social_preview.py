# -*- coding: utf-8 -*-
"""生成 GitHub 社交预览图（1280×640）。"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import matplotlib.font_manager as fm

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
if not os.path.exists(FONT_PATH):
    cands = [f.fname for f in fm.fontManager.ttflist if 'CJK' in f.name]
    FONT_PATH = cands[0] if cands else None

from matplotlib.font_manager import FontProperties
F = FontProperties(fname=FONT_PATH) if FONT_PATH else None
FB = FontProperties(fname=FONT_PATH, weight='bold') if FONT_PATH else None

BURG = '#7A1F2B'
BURG_L = '#B85C68'
GOLD = '#C89B3C'
INK = '#1A1A1A'
PAPER = '#FAF7F2'

W, H = 12.8, 6.4
fig = plt.figure(figsize=(W, H), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

# 背景纸色
ax.add_patch(Rectangle((0, 0), W, H, facecolor=PAPER, edgecolor='none'))
# 左侧勃艮第竖条
ax.add_patch(Rectangle((0, 0), 0.28, H, facecolor=BURG, edgecolor='none'))

# 装饰：右侧淡色大圆
ax.add_patch(plt.Circle((W - 0.4, H - 0.2), 2.2, facecolor='#F0E4E5', edgecolor='none', alpha=0.45))
ax.add_patch(plt.Circle((W - 1.9, 0.2), 1.3, facecolor='#F5EBD8', edgecolor='none', alpha=0.55))

# 顶部标签
ax.text(1.15, 5.62, 'AGENT SKILL · 开源', fontproperties=FB, fontsize=13,
        color=BURG, va='center')
ax.plot([1.15, 2.65], [5.42, 5.42], color=BURG, lw=1.6, solid_capstyle='round')

# 主标题
ax.text(1.15, 4.72, 'Industry Research', fontproperties=FB, fontsize=46,
        color=INK, va='center')
ax.text(1.15, 3.92, 'Deep Dive', fontproperties=FB, fontsize=46,
        color=BURG, va='center')

# 分隔细线
ax.plot([1.18, 5.65], [3.40, 3.40], color=GOLD, lw=1.2, alpha=0.8)

# 副标题
ax.text(1.15, 2.92, '决策导向的行业调研方法论', fontproperties=F, fontsize=22,
        color='#3A3A3A', va='center')
ax.text(1.15, 2.34, '从"行业是什么样"到"我该不该进"', fontproperties=F, fontsize=22,
        color='#3A3A3A', va='center')

# 能力标签
tags = ['8 册方法论', '8 类图表', 'Word 报告', '反幻觉纪律']
x = 1.15
for t in tags:
    wpx = 0.20 + len(t) * 0.215
    ax.add_patch(FancyBboxPatch((x, 1.52), wpx, 0.46,
                                boxstyle='round,pad=0.02,rounding_size=0.12',
                                facecolor='white', edgecolor=BURG_L, linewidth=1.1))
    ax.text(x + wpx / 2, 1.75, t, fontproperties=F, fontsize=12.5,
            color=BURG, ha='center', va='center')
    x += wpx + 0.16

# 底部信息
ax.plot([1.15, 7.9], [1.14, 1.14], color='#D8D0C4', lw=0.9)
ax.text(1.15, 0.78, 'SKILL.md  ·  Python 3.8+  ·  MIT', fontproperties=F, fontsize=13,
        color='#6B6B6B', va='center')

# 右侧：用示例图做视觉主体（先铺卡片，再放图，保证图层顺序）
CARD_X, CARD_Y, CARD_W, CARD_H = 8.20, 1.12, 4.24, 3.78
ax.add_patch(FancyBboxPatch((CARD_X, CARD_Y), CARD_W, CARD_H,
                            boxstyle='round,pad=0.06,rounding_size=0.14',
                            facecolor='white', edgecolor='#E2D8CE', linewidth=1.0,
                            zorder=1))
# 卡片顶部金色细条
ax.add_patch(Rectangle((CARD_X + 0.02, CARD_Y + CARD_H - 0.10), CARD_W - 0.04, 0.06,
                       facecolor=GOLD, edgecolor='none', zorder=2, alpha=0.85))
ax.text(CARD_X + CARD_W / 2, CARD_Y + CARD_H + 0.30, '真实产出 · 一键生成',
        fontproperties=FB, fontsize=12.5, color='#8A6B3A', ha='center', va='center')

try:
    img = plt.imread('examples/fig1_market_size.png')
    axi = fig.add_axes([0.653, 0.235, 0.288, 0.50])
    axi.imshow(img)
    axi.axis('off')
except Exception:
    ax.text(CARD_X + CARD_W / 2, CARD_Y + CARD_H / 2, '8 类图表',
            fontproperties=FB, fontsize=18, color=BURG, ha='center', va='center')

# 右下角仓库信息
ax.text(CARD_X + CARD_W / 2, 0.62, 'github.com/ccjjqq1211/industry-research-deep-dive',
        fontproperties=F, fontsize=11.5, color='#8A8A8A', ha='center', va='center')

plt.savefig('docs/social-preview.png', dpi=100, facecolor=PAPER,
            bbox_inches=None, pad_inches=0)
print('已生成 docs/social-preview.png')
