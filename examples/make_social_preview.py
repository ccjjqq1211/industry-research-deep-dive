# -*- coding: utf-8 -*-
"""生成 GitHub 社交预览图（1280×640）。

用法（仓库根目录）：
    python examples/make_social_preview.py          # 同时生成英文版与中文版
    python examples/make_social_preview.py en       # 只生成英文版
    python examples/make_social_preview.py zh       # 只生成中文版

输出：
    docs/social-preview.png       英文版（GitHub Social preview 用，面向海外访客）
    docs/social-preview.zh.png    中文版（README.zh.md 用）
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, fontManager
from matplotlib.patches import FancyBboxPatch, Rectangle

BURG = '#7A1F2B'
BURG_L = '#B85C68'
GOLD = '#C89B3C'
INK = '#1A1A1A'
GREY = '#3A3A3A'
PAPER = '#FAF7F2'

W, H = 12.8, 6.4
DPI = 100

TEXT = {
    'en': {
        'out': 'docs/social-preview.png',
        'label': 'AGENT SKILL · OPEN SOURCE',
        'sub': ['Industry research that ends in a verdict:',
                'should you enter, how, and when to stop.'],
        'sub_size': 20,
        'tags': ['10 manuals', '8 chart types', 'Word reports', 'No invented facts'],
        'foot': 'SKILL.md · Python 3.8+ · MIT · Chinese-native reports',
        'card': 'Real output · Chinese-native reports',
    },
    'zh': {
        'out': 'docs/social-preview.zh.png',
        'label': 'AGENT SKILL · 开源',
        'sub': ['决策导向的行业调研方法论',
                '从“行业是什么样”到“我该不该进”'],
        'sub_size': 22,
        'tags': ['10 册方法论', '8 类图表', 'Word 报告', '反幻觉纪律'],
        'foot': 'SKILL.md · Python 3.8+ · MIT · 中文原生',
        'card': '真实产出 · 中文图表与报告',
    },
}


def pick_font():
    path = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
    if os.path.exists(path):
        return path
    cands = [f.fname for f in fontManager.ttflist if 'CJK' in f.name]
    return cands[0] if cands else None


def build(lang, font_path):
    t = TEXT[lang]
    regular = FontProperties(fname=font_path) if font_path else None
    bold = FontProperties(fname=font_path, weight='bold') if font_path else None

    fig = plt.figure(figsize=(W, H), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')

    def put(x, y, s, fp, size, color, ha='left', zorder=3):
        return ax.text(x, y, s, fontproperties=fp, fontsize=size, color=color,
                       ha=ha, va='center', zorder=zorder)

    # 背景与装饰
    ax.add_patch(Rectangle((0, 0), W, H, facecolor=PAPER, edgecolor='none'))
    ax.add_patch(Rectangle((0, 0), 0.28, H, facecolor=BURG, edgecolor='none'))
    ax.add_patch(plt.Circle((W - 0.4, H - 0.2), 2.2, facecolor='#F0E4E5',
                            edgecolor='none', alpha=0.45))
    ax.add_patch(plt.Circle((W - 1.9, 0.2), 1.3, facecolor='#F5EBD8',
                            edgecolor='none', alpha=0.55))

    # 左栏文字区可用宽度
    LEFT = 1.15
    RIGHT = 7.90
    TAG_Y = 1.68   # 标签中心高度；上方留出副标题第二行的空间

    put(LEFT, 5.62, t['label'], bold, 13, BURG)
    ax.plot([LEFT, LEFT + 1.5], [5.42, 5.42], color=BURG, lw=1.6, solid_capstyle='round')
    put(LEFT, 4.72, 'Industry Research', bold, 46, INK)
    put(LEFT, 3.92, 'Deep Dive', bold, 46, BURG)
    ax.plot([LEFT + 0.03, 5.65], [3.40, 3.40], color=GOLD, lw=1.2, alpha=0.8)

    subs = [put(LEFT, 2.96, t['sub'][0], regular, t['sub_size'], GREY),
            put(LEFT, 2.42, t['sub'][1], regular, t['sub_size'], GREY)]
    foot = put(LEFT, 0.74, t['foot'], regular, 13, '#6B6B6B')

    # 能力标签：按真实文字宽度排布，保证不越界
    tags = []
    for s in t['tags']:
        tags.append(put(0, TAG_Y, s, regular, 12, BURG, ha='center'))
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    def width_in(artist):
        return artist.get_window_extent(renderer).width / DPI

    # 副标题与底部行若超出左栏宽度则自动缩小字号
    for artist in subs + [foot]:
        while width_in(artist) > RIGHT - LEFT and artist.get_fontsize() > 12:
            artist.set_fontsize(artist.get_fontsize() - 0.5)
            fig.canvas.draw()

    pad, gap = 0.30, 0.16
    total = sum(width_in(a) for a in tags) + pad * len(tags) + gap * (len(tags) - 1)
    while total > RIGHT - LEFT and tags[0].get_fontsize() > 9:
        for a in tags:
            a.set_fontsize(a.get_fontsize() - 0.5)
        fig.canvas.draw()
        total = sum(width_in(a) for a in tags) + pad * len(tags) + gap * (len(tags) - 1)

    x = LEFT
    for a in tags:
        w = width_in(a) + pad
        ax.add_patch(FancyBboxPatch((x, TAG_Y - 0.23), w, 0.46,
                                    boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor='white', edgecolor=BURG_L, linewidth=1.1))
        a.set_position(((x + w / 2), TAG_Y))
        x += w + gap

    ax.plot([LEFT, RIGHT], [1.10, 1.10], color='#D8D0C4', lw=0.9)

    # 右侧：示例图卡片
    CX, CY, CW, CH = 8.20, 1.12, 4.24, 3.78
    ax.add_patch(FancyBboxPatch((CX, CY), CW, CH,
                                boxstyle='round,pad=0.06,rounding_size=0.14',
                                facecolor='white', edgecolor='#E2D8CE',
                                linewidth=1.0, zorder=1))
    ax.add_patch(Rectangle((CX + 0.02, CY + CH - 0.10), CW - 0.04, 0.06,
                           facecolor=GOLD, edgecolor='none', zorder=2, alpha=0.85))
    card_label = put(CX + CW / 2, CY + CH + 0.30, t['card'], bold, 12.5, '#8A6B3A', ha='center')
    fig.canvas.draw()
    while width_in(card_label) > CW + 0.9 and card_label.get_fontsize() > 10:
        card_label.set_fontsize(card_label.get_fontsize() - 0.5)
        fig.canvas.draw()

    try:
        img = plt.imread('examples/fig1_market_size.png')
        axi = fig.add_axes([0.653, 0.235, 0.288, 0.50])
        axi.imshow(img)
        axi.axis('off')
    except Exception:
        put(CX + CW / 2, CY + CH / 2, '8 chart types', bold, 18, BURG, ha='center')

    put(CX + CW / 2, 0.62, 'github.com/ccjjqq1211/industry-research-deep-dive',
        regular, 11.5, '#8A8A8A', ha='center')

    fig.savefig(t['out'], dpi=DPI, facecolor=PAPER, bbox_inches=None, pad_inches=0)
    plt.close(fig)
    print(f'已生成 {t["out"]}')


def main():
    langs = sys.argv[1:] or ['en', 'zh']
    font_path = pick_font()
    for lang in langs:
        build(lang, font_path)


if __name__ == '__main__':
    main()
