# -*- coding: utf-8 -*-
"""
端到端示例：用公开数据跑通「数据 → 8 张图 → Word 报告 → 质量闸门」全流程。

数据口径：中国新能源汽车销量（中汽协口径），2020–2025 年。
运行后在本目录生成 fig1–fig8 与 示例报告.docx。
用途：让访客在 1 分钟内看到本 Skill 的真实产出形态。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
import generate_report_template as R  # noqa: E402

OUT = HERE
YEARS = ['2020', '2021', '2022', '2023', '2024', '2025']

# 中国新能源汽车销量（万辆）与渗透率（%），中汽协口径
SALES = [136.7, 352.1, 688.7, 949.5, 1286.6, 1640.0]
PENETRATION = [5.4, 13.4, 25.6, 31.6, 40.9, 50.3]

# 燃油车与新能源销量结构（万辆），用于堆叠图
ICE = [2380.0, 2260.0, 1990.0, 2050.0, 1850.0, 1620.0]
NEV = SALES

# 细分市场结构（%），合计 100
SEG_LABELS = ['纯电动', '插电混动', '增程式']
SEG_SIZES = [62.0, 28.0, 10.0]

# 产业链环节毛利率（%），未知处填 None
CHAIN_SEGMENTS = ['锂矿/正极材料', '动力电池', '电驱系统', '整车制造', '经销与后市场']
CHAIN_SHARE = [12.0, 22.0, 15.0, 38.0, 13.0]
CHAIN_MARGIN = [38.0, 22.0, 18.0, 12.0, None]

# 五力评分（1 压力最弱 – 5 压力最强）
FORCES_CATS = ['现有竞争', '供应商议价', '购买者议价', '替代品威胁', '新进入者']
FORCES_VALS = [5, 3, 4, 3, 3]

# 动力电池均价走势（元/Wh）
PRICE_YEARS = ['2021', '2022', '2023', '2024', '2025']
PACK_PRICE = [0.84, 0.95, 0.72, 0.55, 0.45]
CELL_PRICE = [0.66, 0.76, 0.55, 0.41, 0.33]

# 度电成本下降（美元/kWh），用于半对数图
COST_YEARS = ['2015', '2017', '2019', '2021', '2023', '2025']
COST = [530, 300, 190, 132, 115, 98]

# BCG 气泡：x=相对份额(0-1)，y=市场增速(%)，size=规模权重
BCG = [
    {'x': 0.82, 'y': 28, 'size': 1500, 'label': '纯电乘用车'},
    {'x': 0.55, 'y': 65, 'size': 700, 'label': '插电混动'},
    {'x': 0.38, 'y': 88, 'size': 420, 'label': '增程式'},
    {'x': 0.62, 'y': 18, 'size': 620, 'label': '新能源商用车'},
    {'x': 0.24, 'y': 45, 'size': 380, 'label': '换电服务'},
]

SRC = '中国汽车工业协会；示例数据，口径与数值仅供演示'


def build_charts():
    R.chart_market_size(YEARS, SALES, [None] + [
        round((SALES[i] - SALES[i - 1]) / SALES[i - 1] * 100, 1) for i in range(1, len(SALES))
    ], '中国新能源汽车销量与增速（口径：中汽协，万辆）',
        os.path.join(OUT, 'fig1_market_size.png'), unit='万辆')

    R.chart_market_share(SEG_LABELS, SEG_SIZES, '新能源乘用车销量结构（按动力形式）',
                        os.path.join(OUT, 'fig2_market_share.png'), center_text='100%')

    R.chart_five_forces(FORCES_CATS, FORCES_VALS, '新能源汽车整车制造五力评分',
                        os.path.join(OUT, 'fig3_five_forces.png'))

    R.chart_value_chain(CHAIN_SEGMENTS, CHAIN_SHARE, CHAIN_MARGIN,
                        '产业链价值分布与各环节毛利率', os.path.join(OUT, 'fig4_value_chain.png'))

    R.chart_stacked_trend(YEARS, [ICE, NEV], ['燃油车', '新能源汽车'],
                          '中国汽车销量结构：燃油车 vs 新能源（万辆）',
                          os.path.join(OUT, 'fig5_stacked_trend.png'),
                          ylabel='销量（万辆）')

    R.chart_price_trend(PRICE_YEARS, [PACK_PRICE, CELL_PRICE],
                        ['电池包均价', '电芯均价'],
                        '动力电池价格走势（元/Wh）',
                        os.path.join(OUT, 'fig6_price_trend.png'), ylabel='元/Wh')

    R.chart_cost_decline(COST_YEARS, COST, '动力电池度电成本下降曲线（半对数）',
                         os.path.join(OUT, 'fig7_cost_decline.png'), unit='美元/kWh')

    R.chart_bcg_matrix(BCG, '新能源赛道 BCG 定位（份额 × 增速）',
                       os.path.join(OUT, 'fig8_bcg.png'))


def build_report():
    from docx import Document

    doc = Document()
    for s in doc.sections:
        from docx.shared import Cm
        s.top_margin = Cm(2.2); s.bottom_margin = Cm(2.2)
        s.left_margin = Cm(2.5); s.right_margin = Cm(2.5)

    R.add_heading(doc, '一、市场总量与增速', level=1)
    R.add_para(doc, '结论先行：中国新能源汽车销量由 2020 年的 136.7 万辆增至 2025 年的 '
                    '1640.0 万辆，五年复合增速约 64%；渗透率由 5.4% 升至 50.3%，'
                    '行业已从政策驱动切换为产品驱动。本节数据为演示用示例，正式报告须替换为'
                    '经核实的最新口径。')
    R.add_chart(doc, os.path.join(OUT, 'fig1_market_size.png'),
                '图1 中国新能源汽车销量与增速', SRC)

    R.add_heading(doc, '二、销量结构与渗透', level=2)
    R.add_para(doc, '纯电动仍是主力，插混与增程在 2023 年后快速放量，成为增速最高的细分。')
    R.add_chart(doc, os.path.join(OUT, 'fig2_market_share.png'),
                '图2 新能源乘用车销量结构', SRC)
    R.add_chart(doc, os.path.join(OUT, 'fig5_stacked_trend.png'),
                '图5 燃油车与新能源销量结构变化', SRC)

    R.add_heading(doc, '三、竞争强度与产业链利润分布', level=1)
    R.add_para(doc, '整车环节竞争最激烈、毛利率最低；上游材料与电池环节分走较多利润，'
                    '但价格下行压力大。')
    R.add_chart(doc, os.path.join(OUT, 'fig3_five_forces.png'),
                '图3 整车制造五力评分', SRC)
    R.add_chart(doc, os.path.join(OUT, 'fig4_value_chain.png'),
                '图4 产业链价值分布与毛利率', SRC)

    R.add_heading(doc, '四、成本曲线与赛道定位', level=1)
    R.add_para(doc, '电池成本十年下降约一个数量级，是渗透率提升的核心驱动；'
                    '增程与插混处于高增速象限，纯电乘用车规模最大但增速回落。')
    R.add_chart(doc, os.path.join(OUT, 'fig6_price_trend.png'),
                '图6 动力电池价格走势', SRC)
    R.add_chart(doc, os.path.join(OUT, 'fig7_cost_decline.png'),
                '图7 度电成本下降曲线', SRC)
    R.add_chart(doc, os.path.join(OUT, 'fig8_bcg.png'),
                '图8 新能源赛道 BCG 定位', SRC)

    R.add_heading(doc, '五、数据表与结论', level=1)
    R.add_table(doc,
                ['年份', '销量（万辆）', '渗透率（%）', '同比增速（%）'],
                [[YEARS[i], f'{SALES[i]:,.1f}', f'{PENETRATION[i]:.1f}',
                  '—' if i == 0 else f'{(SALES[i] - SALES[i - 1]) / SALES[i - 1] * 100:.1f}']
                 for i in range(len(YEARS))],
                widths=[2.4, 3.2, 3.2, 3.2])

    R.add_para(doc, '判决示例：行业总量仍在增长但增速放缓，进入策略应从"追总量"转向'
                    '"选细分"——高增速的插混/增程与换电服务值得优先评估，纯电乘用车需以'
                    '差异化定位避开正面价格战。以上为方法演示，不构成投资建议。')

    issues = R.validate_docx(doc)
    out = os.path.join(OUT, '示例报告_新能源汽车.docx')
    doc.save(out)
    return out, issues


if __name__ == '__main__':
    build_charts()
    print('图表已生成：fig1–fig8')
    path, issues = build_report()
    print('报告已生成：', path)
    print('质量闸门问题数：', len(issues))
    for it in issues:
        print('  -', it)
