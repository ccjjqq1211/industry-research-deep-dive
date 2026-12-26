#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
行业深度研究报告模板工具库（通用版）
麦肯锡风格 · 勃艮第红主色 · 8 类图表函数 + Word 排版工具函数

依赖说明（与运行环境）：
- 图表函数（chart_*）仅需要 matplotlib、numpy；
- Word 排版函数（add_*）额外需要 python-docx；未安装时调用 Word 函数会给出中文提示，
  不会影响纯图表生成。
- 所有入参长度/类型/取值在函数入口做中文校验，非法输入抛出可读的中文 ValueError，
  不再泄漏 matplotlib 原生英文栈。
- 直接 `python generate_report_template.py` 会在 ./skill_examples/ 下生成全部 8 张示例图，
  便于快速核对出图效果；作为库被 import 时不会产生任何副作用文件。
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import os
import math

# docx 依赖为可选项：仅 Word 排版需要；缺失时只在调用 add_* 函数时报错，不影响图表函数
try:
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    _DOCX_OK = True
except ImportError:
    _DOCX_OK = False

# ===== 麦肯锡风格配色 =====
BURGUNDY = '#7A1F2B'
BURGUNDY_LIGHT = '#B85C68'
BURGUNDY_PALE = '#E8B8BC'
DARK_GRAY = '#333333'
MED_GRAY = '#888888'
LIGHT_GRAY = '#E0E0E0'
GOLD = '#C89B3C'
BLUE_DARK = '#2C4A6B'
GREEN = '#4A7C59'
PALETTE = [BURGUNDY, BURGUNDY_LIGHT, BURGUNDY_PALE, GOLD, BLUE_DARK, GREEN, MED_GRAY]


def _cycling_colors(n):
    """系列数超过固定色板时循环复用，避免 colors[i] 越界 IndexError。"""
    if n <= 0:
        return []
    return [PALETTE[i % len(PALETTE)] for i in range(n)]


def configure_palette(primary=None, light=None, pale=None, accent=None):
    """品牌化场景覆盖默认勃艮第红色板；不传的项保持默认。
    用法：import generate_report_template as R
          R.configure_palette(primary='#1F4E79')   # 主色改深蓝
    覆盖后所有后续出图函数自动使用新色板（运行时读取模块全局常量）。
    """
    global BURGUNDY, BURGUNDY_LIGHT, BURGUNDY_PALE, GOLD, PALETTE
    if primary:
        BURGUNDY = primary
    if light:
        BURGUNDY_LIGHT = light
    if pale:
        BURGUNDY_PALE = pale
    if accent:
        GOLD = accent
    PALETTE = [BURGUNDY, BURGUNDY_LIGHT, BURGUNDY_PALE, GOLD, BLUE_DARK, GREEN, MED_GRAY]


def _as_seq(name, value, expected_len=None, allow_empty=False):
    """把入参归一化为 list，并做类型/长度/非空校验，错误信息为中文。"""
    if value is None:
        if allow_empty:
            return []
        raise ValueError(f'参数 {name} 不能为空（None）；请传入与坐标轴等长的数据列表。')
    if isinstance(value, (str, bytes, dict)):
        raise ValueError(
            f'参数 {name} 应为列表/元组（如 [a, b, c]），当前是 {type(value).__name__}。'
            '若为 dict，请先取 values() 或按函数签名转成列表。')
    if not hasattr(value, '__len__') or not hasattr(value, '__iter__'):
        raise ValueError(f'参数 {name} 不可迭代，当前类型 {type(value).__name__}。')
    seq = list(value)
    if expected_len is not None and len(seq) != expected_len:
        raise ValueError(
            f'参数 {name} 长度应为 {expected_len}，实际为 {len(seq)}；请与时间/类别轴长度对齐。')
    if not allow_empty and len(seq) == 0:
        raise ValueError(f'参数 {name} 为空列表；图表需要至少一个有效数据点。')
    return seq


def _assert_finite(name, seq):
    """拦截 NaN/Inf：检索表里的空单元格最容易变成 float('nan')，
    静默入图会留下断柱/断线，与"空数据要拦"的承诺一致。"""
    for v in seq:
        if v is None:
            continue
        if not math.isfinite(float(v)):
            raise ValueError(
                f'参数 {name} 含 NaN/无穷值（常来自检索表的空单元格/破折号）；'
                '请把缺失点填 None（折线断档）或直接剔除，不要留空导致断柱/断线。')

def _fmt_num(v, decimals=None):
    """按量级定小数位，避免硬编码 0 位把 1.2/1.5/1.9/2.3 四舍五入成 1/2/2/2（图在说谎）。
    decimals 由整组最大值统一决定；传入单值时按自身量级兜底。尾零自动去除（1.20 -> 1.2）。"""
    if v is None:
        return ''
    fv = float(v)
    if decimals is None:
        av = abs(fv)
        decimals = 0 if av >= 100 else (1 if av >= 10 else 2)
    s = f'{fv:,.{decimals}f}'
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s

def _decimals_for(seq):
    """整组数值统一精度：max≥100 用 0 位，10–100 用 1 位，<10 用 2 位。"""
    av = max(abs(float(x)) for x in seq if x is not None)
    return 0 if av >= 100 else (1 if av >= 10 else 2)

# 中文字体按环境自动回退：优先 Noto 系，其次常见中文字体，最后兜底；避免中文标题变方块
plt.rcParams['font.sans-serif'] = ['Noto Sans CJK SC', 'Noto Sans CJK JP', 'Noto Sans CJK TC',
                                   'WenQuanYi Zen Hei', 'WenQuanYi Micro Hei',
                                   'Microsoft YaHei', 'SimHei', 'PingFang SC',
                                   'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 10
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['axes.edgecolor'] = '#CCCCCC'

def style_ax(ax):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='y', alpha=0.25, linestyle='--', color='#CCCCCC')
    ax.set_axisbelow(True)

# ===== 7张核心图表 + 1张BCG增强图生成函数 =====

def chart_market_size(years, values, growth, title, save_path, unit='亿美元'):
    """图1：市场规模柱状 + 增速折线双轴图
    years: 年份列表 ['2023', '2024', ...]
    values: 市场规模列表（与 years 等长，数值 > 0；全 0 会被拦截）
    growth: 同比增速列表（与 years 等长；None 表示该点无增速；不传则不画折线）。
        单位约定：**百分数数值**，如同比增长 20% 传 20.0（不是 0.2）；
        若疑似误传小数（全部有效值 ≤1.5）会给出中文警告，请核对口径。
    """
    years = _as_seq('years', years)
    n = len(years)
    values = _as_seq('values', values, expected_len=n)
    try:
        values = [float(v) for v in values]
    except (TypeError, ValueError):
        raise ValueError('参数 values 含非数值项；请确认每个年份对应一个数字规模。')
    _assert_finite('values', values)
    if not any(v > 0 for v in values):
        raise ValueError('参数 values 没有正值（全部为 0 或缺失），无法绘制规模柱状图。')
    if growth is None:
        growth = [None] * n
    else:
        growth = _as_seq('growth', growth, expected_len=n)
        growth = [None if g is None else float(g) for g in growth]
        # 口径保护：行业增速多在 5%–100%；若所有有效值都 ≤1.5，高度疑似误传小数 0.2。
        # 自动 ×100 换算为百分数（0.2 → 20.0）并给出中文警告；若确实要画小数增速可忽略警告。
        gnum = [g for g in growth if g is not None]
        if gnum and all(-1.5 <= g <= 1.5 for g in gnum):
            import warnings
            warnings.warn(
                f'growth 当前值为 {gnum}，疑似误传小数（如 0.2 表示 20%）；已自动 ×100 换算为百分数。'
                '本函数约定传百分数数值（20% 传 20.0，不是 0.2）；若确实要画小数增速，请忽略本警告并手动还原。',
                stacklevel=2)
            growth = [None if g is None else round(g * 100, 2) for g in growth]

    fig, ax1 = plt.subplots(figsize=(9, 5), dpi=150)
    x = np.arange(n)
    bars = ax1.bar(x, values, color=BURGUNDY, width=0.55, alpha=0.85, zorder=3)
    vmax = max(values)
    # 标签紧贴柱顶（va=bottom），偏移由 ylim 留白控制，避免按全局 max 固定偏移导致小柱错位
    dec = _decimals_for(values)
    for bar, val in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                 _fmt_num(val, dec), ha='center', va='bottom', fontsize=9,
                 fontweight='bold', color=DARK_GRAY)
    ax1.set_xticks(x)
    ax1.set_xticklabels(years)
    ax1.set_ylabel(f'市场规模（{unit}）', fontsize=10)
    ax1.set_ylim(0, vmax * 1.16)  # 顶部按实际最大值自适应留白，不再固定浪费画布

    valid_growth = [g for g in growth if g is not None]
    if valid_growth:
        ax2 = ax1.twinx()
        growth_valid = [g if g is not None else np.nan for g in growth]
        ax2.plot(x, growth_valid, color=GOLD, marker='o', linewidth=2.5,
                 markersize=6, zorder=5)
        gmin, gmax = min(valid_growth), max(valid_growth)
        head = (gmax - gmin) * 0.18 or (abs(gmax) * 0.18 or 5)
        ax2.set_ylim(gmin - head * 0.6, gmax + head)  # 显式右轴范围，标签不再飞出坐标区
        for i, g in enumerate(growth):
            if g is not None:
                ax2.annotate(f'{g:.1f}%', xy=(i, g), xytext=(0, 8),
                             textcoords='offset points', ha='center', fontsize=8,
                             color=GOLD, fontweight='bold')
        ax2.set_ylabel('同比增速（%）', fontsize=10, color=GOLD)
        # 右轴刻度直接带 % 号，与轴名单位一致，避免读者把 20 误读成 0.2
        ax2.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f'{v:g}%'))
        ax2.spines['top'].set_visible(False)
        ax2.tick_params(axis='y', colors=GOLD)

    style_ax(ax1)
    ax1.set_title(title, fontsize=13, fontweight='bold', pad=20, loc='left')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_market_share(labels, sizes, title, save_path, center_text=''):
    """图2：市场份额环形图
    labels: 厂商名称列表（与 sizes 等长）
    sizes: 对应份额（百分数数值，如 32；全部 > 0；合计偏离 100% 会给出口径提示）
    center_text: 中心显示的文字（如总规模）
    """
    labels = _as_seq('labels', labels)
    sizes = _as_seq('sizes', sizes, expected_len=len(labels))
    try:
        sizes = [float(s) for s in sizes]
    except (TypeError, ValueError):
        raise ValueError('参数 sizes 含非数值项；请确认每个厂商对应一个数字份额。')
    _assert_finite('sizes', sizes)
    if any(s <= 0 for s in sizes):
        raise ValueError('参数 sizes 存在 ≤ 0 的份额；环形图请只放入正向份额，小份额可并入“其他”。')
    total = sum(sizes)
    if abs(total - 100) > 8:
        import warnings
        warnings.warn(
            f'份额合计为 {total:.1f}%，与 100% 偏差较大；请核对口径是否为“可比市场内份额”，'
            '或补齐其他厂商份额后再出图。', stacklevel=2)
    colors = _cycling_colors(len(labels))
    fig, ax = plt.subplots(figsize=(7, 5.5), dpi=150)
    wedges, texts, autotexts = ax.pie(
        sizes, labels=None, autopct='%1.0f%%', startangle=90,
        colors=colors, pctdistance=0.78,
        wedgeprops=dict(width=0.4, edgecolor='white', linewidth=2),
        textprops={'fontsize': 10, 'fontweight': 'bold'}
    )
    for autotext in autotexts:
        autotext.set_color('white')
    if center_text:
        ax.text(0, 0.05, center_text, ha='center', va='center', fontsize=16, fontweight='bold', color=BURGUNDY)
    ax.legend(wedges, [f'{l} ({s:g}%)' for l, s in zip(labels, sizes)],
              loc='lower center', bbox_to_anchor=(0.5, -0.15), ncol=2, frameon=False, fontsize=9)
    ax.set_title(title, fontsize=13, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_five_forces(categories, values, title, save_path):
    """图3：五力分析雷达图
    categories: 五力维度名称（5 项，如 现有竞争者/供应商议价/购买者议价/替代品/新进入者）
    values: 对应评分，取值 1–5（1=压力最弱，5=压力最强）；越界会被拦截提示
    """
    categories = _as_seq('categories', categories)
    if len(categories) != 5:
        raise ValueError(f'五力雷达图需要恰好 5 个维度，当前为 {len(categories)} 个。')
    values = _as_seq('values', values, expected_len=5)
    try:
        values = [float(v) for v in values]
    except (TypeError, ValueError):
        raise ValueError('参数 values 含非数值项；请为 5 个维度各给一个 1–5 的评分。')
    if any(v < 1 or v > 5 for v in values):
        raise ValueError('五力评分应在 1–5 之间；检测到越界分值（<1 或 >5），请先按量表校准。')

    angles = np.linspace(0, 2 * np.pi, 5, endpoint=False).tolist()
    values_plot = values + values[:1]
    angles_plot = angles + angles[:1]
    fig, ax = plt.subplots(figsize=(6, 6), dpi=150, subplot_kw=dict(projection='polar'))
    ax.plot(angles_plot, values_plot, color=BURGUNDY, linewidth=2)
    ax.fill(angles_plot, values_plot, color=BURGUNDY, alpha=0.25)
    ax.set_xticks(angles)
    ax.set_xticklabels(categories, fontsize=10)
    ax.set_ylim(0, 5.8)  # r 轴上限留 ~16% 余量，避免 5 分顶点标签溢出画布被裁、与轴名重叠
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(['1', '2', '3', '4', '5'], fontsize=8, color=MED_GRAY)
    # 每个维度顶点直接标注分值；满分附近标签少外偏，避免顶到外围轴名
    for ang, val, cat in zip(angles, values, categories):
        offset = 0.28 if val >= 4.5 else 0.42
        ax.annotate(f'{val:g}', xy=(ang, val), xytext=(ang, val + offset),
                    ha='center', va='center', fontsize=9, fontweight='bold',
                    color=BURGUNDY)
    ax.grid(color='#CCCCCC', linestyle='--', alpha=0.5)
    ax.set_title(title, fontsize=13, fontweight='bold', pad=24)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_value_chain(segments, sizes, margins, title, save_path):
    """图4：产业链利润池水平条形图
    segments: 产业链环节名称（与 sizes、margins 等长）
    sizes: 各环节价值占比（%，数值 > 0）
    margins: 各环节毛利率（%，与 segments 等长；未知可用 None 并在标签中省略）
    """
    segments = _as_seq('segments', segments)
    n = len(segments)
    sizes = _as_seq('sizes', sizes, expected_len=n)
    try:
        sizes = [float(s) for s in sizes]
    except (TypeError, ValueError):
        raise ValueError('参数 sizes 含非数值项；请为每个环节填一个数字占比。')
    _assert_finite('sizes', sizes)
    if margins is None:
        margins = [None] * n
    else:
        margins = _as_seq('margins', margins, expected_len=n)
    colors = _cycling_colors(n)
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    y_pos = np.arange(n)
    bars = ax.barh(y_pos, sizes, color=colors, alpha=0.85, height=0.6, zorder=3)
    for i, bar in enumerate(bars):
        m = margins[i]
        label = f'占比{sizes[i]:g}%' + (f' | 毛利率~{m:g}%' if m is not None else '')
        ax.text(bar.get_width() + max(sizes) * 0.015, bar.get_y() + bar.get_height() / 2,
                label, va='center', fontsize=9)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(segments, fontsize=10)
    ax.set_xlabel('价值占比（%）', fontsize=10)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='x', alpha=0.25, linestyle='--')
    ax.set_axisbelow(True)
    ax.set_title(title, fontsize=13, fontweight='bold', pad=15, loc='left')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_stacked_trend(years, series_data, labels, title, save_path, ylabel='占比（%）'):
    """图5：堆叠柱状图（份额演变 / 结构变化 / 绝对规模结构均可）
    years: 时间点列表
    series_data: 各系列数据列表 [[系列1], [系列2], ...]，每个子列表与 years 等长
    labels: 各系列名称（与 series_data 等长）
    ylabel: 纵轴标题；画绝对量时显式传入，如 ylabel='市场规模（亿元）'
    """
    years = _as_seq('years', years)
    n = len(years)
    series_data = _as_seq('series_data', series_data)
    labels = _as_seq('labels', labels, expected_len=len(series_data))
    for i, data in enumerate(series_data):
        _as_seq(f'series_data[{i}]（{labels[i]}）', data, expected_len=n)
    colors = _cycling_colors(len(series_data))
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    x = np.arange(n)
    bottom = np.zeros(n)
    for i, (data, label) in enumerate(zip(series_data, labels)):
        _assert_finite(f'series_data[{i}]（{label}）', data)
        data = np.array([float(v) for v in data])
        ax.bar(x, data, bottom=bottom, width=0.6, label=label,
               color=colors[i], alpha=0.85, zorder=3)
        bottom += data
    ax.set_xticks(x)
    ax.set_xticklabels(years)
    ax.set_ylabel(ylabel, fontsize=10)
    # 图例外置到绘图区右侧，避免压在最后一根柱子上
    ax.legend(loc='upper left', bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=9)
    style_ax(ax)
    ax.set_title(title, fontsize=13, fontweight='bold', pad=15, loc='left')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_price_trend(months, series_list, labels, title, save_path, ylabel='价格'):
    """图6：价格/趋势走势多序列折线图
    months: 时间点列表
    series_list: 各系列数据列表（子列表与 months 等长；None 表示该点缺失）
    labels: 各系列名称（与 series_list 等长）；系列数超过 4 时颜色/标记自动循环
    """
    months = _as_seq('months', months)
    n = len(months)
    series_list = _as_seq('series_list', series_list)
    labels = _as_seq('labels', labels, expected_len=len(series_list))
    for i, data in enumerate(series_list):
        _as_seq(f'series_list[{i}]（{labels[i]}）', data, expected_len=n)
    markers_cycle = ['o', 's', '^', 'D', 'v', 'P', 'X']
    colors = _cycling_colors(len(series_list))
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    x = np.arange(n)
    for i, (data, label) in enumerate(zip(series_list, labels)):
        _assert_finite(f'series_list[{i}]（{label}）', data)
        data_valid = [v if v is not None else np.nan for v in data]
        ax.plot(x, data_valid, color=colors[i],
                marker=markers_cycle[i % len(markers_cycle)], linewidth=2.5,
                markersize=6, label=label, zorder=5)
    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=30, ha='right')
    ax.set_ylabel(ylabel, fontsize=10)
    ax.legend(loc='upper left', bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=9)
    style_ax(ax)
    ax.set_title(title, fontsize=13, fontweight='bold', pad=15, loc='left')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_cost_decline(years, cost, title, save_path, unit=''):
    """图7：成本/效率下降半对数折线图（指数级下降时使用）
    years: 年份列表
    cost: 成本列表（与 years 等长，全部 > 0；非正值无法取对数会被拦截提示）
    unit: 纵轴单位说明，如 '美元/千卡'；默认只画数值
    """
    years = _as_seq('years', years)
    n = len(years)
    cost = _as_seq('cost', cost, expected_len=n)
    try:
        cost = [float(c) for c in cost]
    except (TypeError, ValueError):
        raise ValueError('参数 cost 含非数值项。')
    _assert_finite('cost', cost)
    if any(c <= 0 for c in cost):
        raise ValueError('半对数图要求 cost 全部为正数；存在 0 或负值，请改用普通折线图或先剔除。')

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.semilogy(years, cost, color=BURGUNDY, marker='o', linewidth=2.5,
                markersize=7, zorder=5)
    # 半对数轴：按 1–9 倍主刻度显示普通数字，关闭 2×10² 这类科学计数法记号
    ax.yaxis.set_major_locator(ticker.LogLocator(base=10.0, subs=(1, 2, 3, 4, 5, 6, 7, 8, 9)))
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f'{v:g}'))
    ax.yaxis.set_minor_formatter(ticker.NullFormatter())
    # 标签用相对点偏移，替代 c*1.3 在对数轴上被推得很远的固定倍率
    for i, c in enumerate(cost):
        ax.annotate(f'{c:g}', xy=(i, c), xytext=(0, 9),
                    textcoords='offset points', ha='center', fontsize=9,
                    fontweight='bold', color=BURGUNDY)
    if unit:
        ax.set_ylabel(unit, fontsize=10)
    style_ax(ax)
    ax.set_title(title, fontsize=12, fontweight='bold', pad=15, loc='left')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

def chart_bcg_matrix(bubbles, title, save_path):
    """图8（增强）：波士顿矩阵四象限气泡图
    bubbles: list of dict，每项支持键：
        x: 相对份额 0–1；y: 增长率 0–100；size: 气泡面积（可选，默认 700）；
        label: 气泡标签；color: 可选，缺省按象限自动取色
    四象限：右上明星 / 左上问题 / 右下现金牛 / 左下瘦狗
    """
    bubbles = _as_seq('bubbles', bubbles)
    auto = {('hi', 'hi'): BURGUNDY, ('lo', 'hi'): GOLD,
            ('hi', 'lo'): GREEN, ('lo', 'lo'): MED_GRAY}
    norm = {0: 'lo'}
    for b in bubbles:
        if not isinstance(b, dict):
            raise ValueError('bubbles 每一项应为 dict，形如 {"x":0.8,"y":70,"label":"赛道"}。')
        if 'x' not in b or 'y' not in b or 'label' not in b:
            raise ValueError('每个气泡至少包含 x、y、label 三个键；color 可选。')
        x, y = float(b['x']), float(b['y'])
        if not (0 <= x <= 1):
            raise ValueError(f'气泡「{b["label"]}」的 x（相对份额）应在 0–1 之间，当前 {x}。')
        if not (0 <= y <= 100):
            raise ValueError(f'气泡「{b["label"]}」的 y（增长率）应在 0–100 之间，当前 {y}。')
        if 'color' not in b or b['color'] is None:
            b['color'] = auto[('hi' if x >= 0.5 else 'lo', 'hi' if y >= 50 else 'lo')]

    fig, ax = plt.subplots(figsize=(8.5, 6), dpi=150)
    ax.axhspan(50, 100, xmin=0.5, xmax=1.0, color=BURGUNDY, alpha=0.08)
    ax.axhspan(50, 100, xmin=0.0, xmax=0.5, color=GOLD, alpha=0.10)
    ax.axhspan(0, 50, xmin=0.5, xmax=1.0, color=GREEN, alpha=0.08)
    ax.axhspan(0, 50, xmin=0.0, xmax=0.5, color=MED_GRAY, alpha=0.10)
    ax.axvline(0.5, color='#999999', linewidth=1, linestyle='--')
    ax.axhline(50, color='#999999', linewidth=1, linestyle='--')
    for b in bubbles:
        ax.scatter(b['x'], b['y'], s=b.get('size', 700), color=b['color'],
                   alpha=0.78, zorder=5, edgecolors='white', linewidth=1.5)
        # 标签统一放在气泡上方外侧，避免与象限角标文字重叠
        ax.annotate(b['label'], xy=(b['x'], b['y']), xytext=(0, 13),
                    textcoords='offset points', ha='center', va='bottom',
                    fontsize=8.5, fontweight='bold', color=DARK_GRAY, zorder=6)
    # 象限说明文字放在各象限外缘、字号较小，不与气泡标签争抢中心区
    ax.text(0.75, 99, '明星（高增长·高份额）加大投入', ha='center', va='top',
            fontsize=8, color=BURGUNDY, fontweight='bold')
    ax.text(0.25, 99, '问题（高增长·低份额）择优加注', ha='center', va='top',
            fontsize=8, color=GOLD, fontweight='bold')
    ax.text(0.75, 1, '现金牛（低增长·高份额）收割现金流', ha='center', va='bottom',
            fontsize=8, color=GREEN, fontweight='bold')
    ax.text(0.25, 1, '瘦狗（低增长·低份额）收缩退出', ha='center', va='bottom',
            fontsize=8, color=MED_GRAY, fontweight='bold')
    ax.set_xlim(0, 1); ax.set_ylim(0, 105)
    ax.set_xlabel('相对市场份额（高 →）', fontsize=10)
    ax.set_ylabel('市场增长率（高 ↑）', fontsize=10)
    ax.set_xticks([]); ax.set_yticks([])
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.set_title(title, fontsize=13, fontweight='bold', pad=15, loc='left')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

# ===== Word文档工具函数 =====

def _require_docx():
    if not _DOCX_OK:
        raise RuntimeError(
            '生成/排版 Word 需要先安装 python-docx（pip install python-docx）；'
            '本技能的图表函数不依赖该库，纯出图时无需安装。')

def set_cell_bg(cell, color_hex):
    _require_docx()
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tc_pr.append(shd)

def add_heading(doc, text, level=1):
    _require_docx()
    if level not in (1, 2, 3):
        raise ValueError(
            f'add_heading 的 level 仅支持 1/2/3（当前 {level}）；'
            'Word 没有更深级别的预设标题样式，更深层级请用 level=3 后加粗正文代替。')
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = '微软雅黑'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
        if level == 1:
            run.font.color.rgb = RGBColor(122, 31, 43)
            run.font.size = Pt(16)
        elif level == 2:
            run.font.color.rgb = RGBColor(30, 30, 30)
            run.font.size = Pt(13)
        elif level == 3:
            run.font.color.rgb = RGBColor(80, 80, 80)
            run.font.size = Pt(11.5)
    return h

def _set_first_line_chars(p, chars=2):
    """首行缩进按字符单位（w:firstLineChars，单位为百分之一字符），正文换字号时缩进随字符数缩放；
    w:firstLine 仅作不识别 firstLineChars 的阅读器回退，不再写死固定厘米值。"""
    pPr = p._p.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind')
        pPr.append(ind)
    ind.set(qn('w:firstLineChars'), str(int(chars * 100)))
    # 回退：按正文 10.5pt、2 字符折算 twips（1pt = 20 twips）
    ind.set(qn('w:firstLine'), str(int(chars * 10.5 * 20)))


def add_para(doc, text, bold=False, indent=True):
    _require_docx()
    p = doc.add_paragraph()
    if indent:
        _set_first_line_chars(p, 2)
    p.paragraph_format.line_spacing = 1.6
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(10.5)
    run.bold = bold
    return p

def add_bullet(doc, text):
    _require_docx()
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.6
    run = p.runs[0] if p.runs else p.add_run()
    run.text = text
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(10.5)
    return p

def add_source(doc, text):
    _require_docx()
    # 避免调用方已自带“来源：/数据来源：”时出现“数据来源：来源：”重复前缀
    prefix = '' if str(text).lstrip().startswith(('来源', '数据来源')) else '数据来源：'
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(14)
    run = p.add_run(prefix + str(text))
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(140, 140, 140)
    run.italic = True

def add_chart(doc, path, caption, source, width=6.2):
    """把已生成的图片插入 Word 并配图注与来源。path 支持字符串路径或 pathlib.Path。"""
    _require_docx()
    if not os.path.exists(str(path)):
        raise FileNotFoundError(
            f'图片不存在：{path}；请先调用 chart_* 系列函数生成 PNG，再把正确路径传给 add_chart。')
    if not str(source).strip():
        import warnings
        warnings.warn(
            'add_chart 的 source 为空；交付规范要求每张图标注数据来源，'
            '否则报告不可溯源，请补来源或显式标注"示例数据"。', stacklevel=2)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    run = p.add_run()
    run.add_picture(str(path), width=Inches(width))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(4)
    run = cap.add_run(caption)
    run.font.name = '微软雅黑'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    run.font.size = Pt(9.5)
    run.bold = True
    run.font.color.rgb = RGBColor(60, 60, 60)
    add_source(doc, source)

def add_table(doc, headers, rows, widths=None):
    _require_docx()
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ''
        p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.name = '微软雅黑'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_bg(hdr[i], BURGUNDY.lstrip('#'))
    _repeat_header_row(table.rows[0])
    for r, row_data in enumerate(rows, start=2):  # start=2：表头是第1行
        if len(row_data) != len(headers):
            raise ValueError(
                f'第 {r} 行有 {len(row_data)} 个字段，但表头是 {len(headers)} 列；'
                '请对齐列数（多余字段删掉、缺列补空串），否则表格会错位。')
        cells = table.add_row().cells
        for i, val in enumerate(row_data):
            cells[i].text = ''
            p = cells[i].paragraphs[0]
            run = p.add_run(str(val))
            run.font.name = '宋体'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            run.font.size = Pt(9.5)
            if i == 0:
                run.bold = True
    if widths:
        for i, w in enumerate(widths):
            if i < len(table.columns):
                table.columns[i].width = Cm(w)  # 先设列宽，再同步单元格，避免 Word 忽略
            for cell in table.columns[i].cells:
                cell.width = Cm(w)
    return table


def _repeat_header_row(row):
    """让表头行跨页重复，并禁止单行跨页拆分（长表友好）。"""
    _require_docx()
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader')
    tblHeader.set(qn('w:val'), 'true')
    trPr.append(tblHeader)
    cantSplit = OxmlElement('w:cantSplit')
    trPr.append(cantSplit)


# ===== 成稿质量闸门（可执行断言，替代纯文字 checklist）=====
_PLACEHOLDER_TOKENS = ('NaN', 'undefined', 'None', '[待填]', 'TODO', 'xxx', 'XXX')


def validate_docx(doc, max_width_in=6.2):
    """成稿交付前的机器质量闸门。

    检查可由程序判定的结构项，返回 [(level, msg)]；阻断级（error）直接抛中文 ValueError，
    告警级（warn）汇总后 warnings.warn，不中断流程。

    检查项：
    - 表格表头无空单元格；每行列数与表头一致（error）
    - 每张插图宽度 ≤ max_width_in 英寸，避免溢出页面（error）
    - 正文未残留 NaN/undefined/None/[待填]/TODO/xxx 等占位符（warn）
    - 每张图都有对应“数据来源：”标注（warn）
    - 标题段落样式属于 Heading 1/2/3（error）
    """
    _require_docx()
    import warnings
    issues = []

    # 1. 表格结构：表头非空 + 列数一致
    for ti, table in enumerate(doc.tables, start=1):
        ncol = len(table.columns)
        header_texts = [c.text.strip() for c in table.rows[0].cells]
        if any(not t for t in header_texts):
            issues.append(('error', f'表格{ti}表头存在空单元格，请补全每一列的表头名称。'))
        for ri, row in enumerate(table.rows[1:], start=2):
            if len(row.cells) != ncol:
                issues.append(('error', f'表格{ti}第{ri}行有 {len(row.cells)} 列，与表头 {ncol} 列不齐，请对齐字段。'))

    # 2. 插图宽度闸门
    max_emu = Inches(max_width_in).emu
    for si, shape in enumerate(doc.inline_shapes, start=1):
        if shape.width is not None and shape.width > max_emu:
            issues.append(('error', f'图片{si}宽度约 {shape.width / 914400:.2f} 英寸，超过 {max_width_in} 英寸，会溢出页面，请调窄。'))

    # 3. 标题样式合法 + 4. 占位符残留扫描
    valid_heading = {'Heading 1', 'Heading 2', 'Heading 3'}
    for pi, p in enumerate(doc.paragraphs, start=1):
        style_name = p.style.name if p.style is not None else ''
        if style_name.startswith('Heading') and style_name not in valid_heading:
            issues.append(('error', f'第{pi}段标题样式「{style_name}」不受支持，请用 add_heading(level=1/2/3)。'))
        text = p.text
        for tok in _PLACEHOLDER_TOKENS:
            if tok in text:
                issues.append(('warn', f'第{pi}段残留占位符「{tok}」：{text[:40].strip()}'))

    # 5. 图片与来源标注数量匹配
    n_img = len(doc.inline_shapes)
    n_src = sum(1 for p in doc.paragraphs if p.text.strip().startswith('数据来源'))
    if n_src < n_img:
        issues.append(('warn', f'共 {n_img} 张插图，但仅 {n_src} 条“数据来源”标注，部分图不可溯源，请补齐。'))

    errors = [m for lvl, m in issues if lvl == 'error']
    if errors:
        raise ValueError('成稿质量闸门未通过：\n - ' + '\n - '.join(errors))
    warns = [m for lvl, m in issues if lvl == 'warn']
    if warns:
        warnings.warn('成稿存在以下告警（不阻断交付，建议复核）：\n - ' + '\n - '.join(warns),
                      stacklevel=2)
    return issues


# ===== 运行示例（仅在直接执行本脚本时触发；被 import 时不产生任何文件）=====
if __name__ == '__main__':
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skill_examples')
    os.makedirs(out_dir, exist_ok=True)

    print('可用图表函数（签名详见 references/script-api.md）：')
    for fn in [chart_market_size, chart_market_share, chart_five_forces,
               chart_value_chain, chart_stacked_trend, chart_price_trend,
               chart_cost_decline, chart_bcg_matrix]:
        print(' -', fn.__name__)

    # 图1 市场规模双轴（示例数据，正式使用须先检索替换）
    chart_market_size(
        years=['2023', '2024', '2025E', '2026E'],
        values=[950, 1850, 3250, 4970],
        growth=[None, 94.7, 75.7, 52.9],
        title='示例：市场规模与同比增速',
        save_path=os.path.join(out_dir, 'example_1_market_size.png'),
        unit='亿美元')

    # 图2 市场份额环形
    chart_market_share(
        labels=['厂商A', '厂商B', '厂商C', '厂商D', '其他'],
        sizes=[38, 24, 16, 12, 10],
        title='示例：市场份额分布',
        save_path=os.path.join(out_dir, 'example_2_market_share.png'),
        center_text='示例')

    # 图3 五力雷达（1–5 分）
    chart_five_forces(
        categories=['现有竞争', '供应商议价', '购买者议价', '替代品威胁', '新进入者威胁'],
        values=[4, 3, 3, 2, 3],
        title='示例：五力评分雷达',
        save_path=os.path.join(out_dir, 'example_3_five_forces.png'))

    # 图4 产业链利润池
    chart_value_chain(
        segments=['上游材料', '核心制造', '组装集成', '渠道销售', '服务运营'],
        sizes=[22, 34, 18, 14, 12],
        margins=[18, 26, 12, 20, 32],
        title='示例：产业链利润池分布',
        save_path=os.path.join(out_dir, 'example_4_value_chain.png'))

    # 图5 堆叠结构（绝对量，演示 ylabel 可自定义）
    chart_stacked_trend(
        years=['2023', '2024', '2025E'],
        series_data=[[420, 510, 600], [260, 330, 410], [150, 220, 300]],
        labels=['细分一', '细分二', '细分三'],
        title='示例：细分市场规模结构演变',
        save_path=os.path.join(out_dir, 'example_5_stacked_trend.png'),
        ylabel='市场规模（亿元）')

    # 图6 价格趋势多序列
    chart_price_trend(
        months=['24Q1', '24Q2', '24Q3', '24Q4', '25Q1'],
        series_list=[[120, 112, 105, 98, 91], [88, 84, 80, 77, 74]],
        labels=['品类A', '品类B'],
        title='示例：主要品类价格走势',
        save_path=os.path.join(out_dir, 'example_6_price_trend.png'),
        ylabel='单价（元）')

    # 图7 成本半对数下降
    chart_cost_decline(
        years=['2021', '2022', '2023', '2024', '2025E'],
        cost=[1000, 620, 380, 235, 150],
        title='示例：单位成本半对数下降曲线',
        save_path=os.path.join(out_dir, 'example_7_cost_decline.png'),
        unit='单位成本（指数化，2021=1000）')

    # 图8 BCG 气泡（其中一个气泡省略 color，验证按象限自动取色不报错）
    chart_bcg_matrix(
        bubbles=[
            {'x': 0.82, 'y': 78, 'size': 1500, 'label': '明星赛道'},
            {'x': 0.30, 'y': 70, 'size': 700, 'label': '问题赛道'},
            {'x': 0.78, 'y': 26, 'size': 1100, 'label': '现金牛'},
            {'x': 0.16, 'y': 18, 'size': 380, 'label': '瘦狗'},
        ],
        title='示例：细分赛道波士顿矩阵',
        save_path=os.path.join(out_dir, 'example_8_bcg.png'))

    print('8 张示例图已输出到：', out_dir)
