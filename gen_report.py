import json, statistics

sectors = [
    {"name":"银行","code":"CI005021.WI","price":11800.9471,"day_chg":0.0033154449,"d5_chg":-0.01851057759410213,"d180_chg":0.052841411431551855,"div_yield":0.043863,"turnover":1.2595228598700012},
    {"name":"证券","code":"CI005165.WI","price":8121.7631,"day_chg":-0.0118299523,"d5_chg":-0.010193355873520327,"d180_chg":-0.0631882500032932,"div_yield":0.020052,"turnover":0.69129006847396},
    {"name":"保险","code":"CI005166.WI","price":2631.2215,"day_chg":-0.0091468271,"d5_chg":-0.015416950787826345,"d180_chg":-0.18787364390019445,"div_yield":0.036646,"turnover":1.0611400046154036},
    {"name":"香港金融","code":"HSF.HI","price":54072.04,"day_chg":-0.0130040526,"d5_chg":-0.030596288975030972,"d180_chg":0.01835359134543224,"div_yield":None,"turnover":None}
]

a_day_top = [{"code":"603123.SH","name":"翠微股份","price":10.07,"day_chg":0.10054644808743175,"d5_chg":0.10416666666666696,"d180_chg":-0.21998450813323},{"code":"002316.SZ","name":"亚联发展","price":4.51,"day_chg":0.03917050691244239,"d5_chg":0.10268948655256714,"d180_chg":-0.18738738738738736},{"code":"300773.SZ","name":"拉卡拉","price":16.31,"day_chg":0.015566625155666348,"d5_chg":0.08084824387011258,"d180_chg":-0.15892377749773523}]
a_180_top = [{"code":"600909.SH","name":"华安证券","price":8.1,"day_chg":0,"d5_chg":0.04922279792746109,"d180_chg":0.22922334522158594},{"code":"600919.SH","name":"江苏银行","price":11.75,"day_chg":0.012931034482758707,"d5_chg":0.01118760757314985,"d180_chg":0.19925964868654966},{"code":"601838.SH","name":"成都银行","price":17.97,"day_chg":0.004471771939631003,"d5_chg":-0.02759740259740273,"d180_chg":0.19370429546041934}]
h_day_top = [{"code":"2328.HK","name":"中国财险","price":16.24,"day_chg":0.014999999999999923,"d5_chg":-0.026962252846015722,"d180_chg":0.06280701908326058},{"code":"0290.HK","name":"国富量子","price":1.73,"day_chg":0.014662756598240448,"d5_chg":0.13815789473684204,"d180_chg":-0.42524916943521596},{"code":"3698.HK","name":"徽商银行","price":4.85,"day_chg":0.010416666666666696,"d5_chg":-0.0637065637065638,"d180_chg":0.43834943829051753}]
h_180_top = [{"code":"3698.HK","name":"徽商银行","price":4.85,"day_chg":0.010416666666666696,"d5_chg":-0.0637065637065638,"d180_chg":0.43834943829051753},{"code":"0440.HK","name":"大新金融","price":48.96,"day_chg":-0.007701661937576104,"d5_chg":-0.01765650080256831,"d180_chg":0.361000186601978},{"code":"2356.HK","name":"大新银行集团","price":14.43,"day_chg":-0.003453038674033217,"d5_chg":-0.03607214428857719,"d180_chg":0.34514656900206186}]
g_day_top = [{"code":"601939.SH","name":"建设银行","price":10.11,"day_chg":0.015060240963855175,"d5_chg":-0.04891815616180639,"d180_chg":0.19256592285803542},{"code":"SMFG.N","name":"三井住友金融集团","price":25.73,"day_chg":0.012992125984251974,"d5_chg":0.03084935897435881,"d180_chg":0.08245687841817408},{"code":"601988.SH","name":"中国银行","price":5.79,"day_chg":0.01047120418848161,"d5_chg":-0.03660565723793674,"d180_chg":0.11963651623775551}]
g_180_top = [{"code":"STT.N","name":"道富银行(STATE STREET)","price":184.92,"day_chg":-0.01138732959101859,"d5_chg":0.050443081117927724,"d180_chg":0.4214887294769656},{"code":"GLE.PA","name":"法国兴业银行","price":84.23,"day_chg":0.005131264916467895,"d5_chg":0.09788842544317022,"d180_chg":0.2806979421232365},{"code":"TD.N","name":"道明银行","price":121.18,"day_chg":0.00024762690879078533,"d5_chg":0.0358150269253783,"d180_chg":0.27126970195885347}]

gsib_median_day = 0.00024762690879078533
gsib_median_d5 = 0.0358150269253783
gsib_up = 14
gsib_down = 13
gsib_flat = 0

ah_top3_premium = [
    {"name":"弘业期货","a_code":"001236.SZ","h_code":"3678.HK","a_price":7.63,"h_price":2.23,"a_day":-0.011658,"h_day":-0.013274,"a_d5":0.014628,"h_d5":0.018265,"a_d180":-0.234704,"h_d180":-0.303735,"premium":296.0098},
    {"name":"国联民生","a_code":"601456.SH","h_code":"1456.HK","a_price":8.97,"h_price":3.98,"a_day":-0.011025,"h_day":-0.014851,"a_d5":0.002235,"h_d5":-0.012407,"a_d180":-0.072812,"h_d180":-0.239074,"premium":160.8529},
    {"name":"郑州银行","a_code":"002936.SZ","h_code":"6196.HK","a_price":1.79,"h_price":0.9,"a_day":-0.011050,"h_day":-0.021739,"a_d5":-0.016484,"h_d5":-0.021739,"a_d180":-0.052910,"h_d180":-0.189189,"premium":130.1955}
]
ah_bot3 = [
    {"name":"招商银行","a_code":"600036.SH","h_code":"3968.HK","a_price":38.97,"h_price":48.9,"a_day":0.000770,"h_day":0.002871,"a_d5":-0.017398,"h_d5":-0.029762,"a_d180":0.045332,"h_d180":0.056594,"premium":-7.7624},
    {"name":"中国平安","a_code":"601318.SH","h_code":"2318.HK","a_price":53.5,"h_price":57.3,"a_day":-0.009626,"h_day":-0.012069,"a_d5":-0.014733,"h_d5":-0.011217,"a_d180":-0.169506,"h_d180":-0.177008,"premium":8.0651},
    {"name":"交通银行","a_code":"601328.SH","h_code":"3328.HK","a_price":6.94,"h_price":7.29,"a_day":0.001443,"h_day":-0.006135,"a_d5":-0.021157,"h_d5":-0.036988,"a_d180":0.080611,"h_d180":0.108892,"premium":10.1839}
]
ah_pair_count = 29
ah_median = 39.6173
ah_prem_cnt = 28
ah_disc_cnt = 1

# ---- helpers ----
def pct(v, force_sign=True):
    if v is None: return "-"
    p = v * 100
    return f"{p:+.2f}%" if force_sign else f"{p:.2f}%"

def pct2(v):
    if v is None: return "-"
    return f"{v*100:.2f}%"

def px(v):
    if v is None: return "-"
    return f"{v:,.2f}"

def px2(v):
    if v is None: return "-"
    return f"{v:.2f}"

def cls(v):
    if v is None: return ""
    return "up" if v > 0 else ("down" if v < 0 else "")

def to(v):
    if v is None: return "-"
    return f"{v:.2f}"

def row(s):
    return f'<tr><td style="text-align:left;padding-left:12px">{s["code"]}</td><td>{s["name"]}</td><td>{px2(s["price"])}</td><td class="{cls(s["day_chg"])}">{pct(s["day_chg"])}</td><td class="{cls(s["d5_chg"])}">{pct(s["d5_chg"])}</td><td class="{cls(s["d180_chg"])}">{pct(s["d180_chg"])}</td></tr>'

def ah_row(p):
    cp = "down" if p["premium"] < 0 else "up"
    return f'<tr><td style="text-align:left;padding-left:12px">{p["name"]}</td><td style="color:var(--muted);font-size:12px">{p["a_code"]}</td><td>{px2(p["a_price"])}</td><td style="color:var(--muted);font-size:12px">{p["h_code"]}</td><td>{px2(p["h_price"])}</td><td class="{cp}">{p["premium"]:+.2f}%</td><td class="{cls(p["a_day"])}">{pct(p["a_day"])}</td><td class="{cls(p["h_day"])}">{pct(p["h_day"])}</td></tr>'

# ---- build ----
parts = []
parts.append('''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>金融产业链日报 — 2026-08-07</title>
<style>
  :root { --red: #e74c3c; --green: #27ae60; --bg: #f5f6fa; --card: #fff; --text: #2c3e50; --muted: #7f8c8d; --border: #e0e4e8; --accent: #1a5276; }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: -apple-system, "Microsoft YaHei", "PingFang SC", sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; }
  .container { max-width: 960px; margin: 0 auto; padding: 24px 16px; }
  .header { text-align: center; padding: 32px 0 24px; border-bottom: 3px solid var(--accent); margin-bottom: 24px; }
  .header h1 { font-size: 26px; font-weight: 700; color: var(--accent); letter-spacing: 2px; }
  .header .date { font-size: 14px; color: var(--muted); margin-top: 6px; }
  .card { background: var(--card); border-radius: 10px; box-shadow: 0 1px 4px rgba(0,0,0,.06); padding: 20px 24px; margin-bottom: 20px; }
  .card h2 { font-size: 17px; font-weight: 700; color: var(--accent); border-left: 4px solid var(--accent); padding-left: 10px; margin-bottom: 16px; }
  .card h3 { font-size: 14px; font-weight: 600; color: #555; margin: 18px 0 8px; }
  .card h3:first-of-type { margin-top: 0; }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th { background: #f0f3f8; text-align: center; padding: 7px 5px; font-weight: 600; color: #555; font-size: 12px; }
  td { text-align: center; padding: 6px 5px; border-bottom: 1px solid var(--border); }
  tr:last-child td { border-bottom: none; }
  .up { color: var(--red); font-weight: 600; }
  .down { color: var(--green); font-weight: 600; }
  .metric-row { display: flex; gap: 16px; flex-wrap: wrap; }
  .metric-item { flex: 1; min-width: 140px; background: #f8f9fb; border-radius: 8px; padding: 14px 16px; text-align: center; }
  .metric-item .label { font-size: 12px; color: var(--muted); margin-bottom: 4px; }
  .metric-item .value { font-size: 20px; font-weight: 700; color: var(--text); }
  .metric-item .sub { font-size: 11px; color: var(--muted); margin-top: 2px; }
  .news-item { padding: 10px 0; border-bottom: 1px dashed var(--border); }
  .news-item:last-child { border-bottom: none; }
  .news-item .tag { display: inline-block; font-size: 11px; padding: 1px 8px; border-radius: 3px; margin-right: 8px; font-weight: 600; vertical-align: middle; }
  .tag-rate { background: #fdebd0; color: #b9770e; }
  .tag-reg { background: #d5f5e3; color: #1e8449; }
  .tag-company { background: #d6eaf8; color: #2471a3; }
  .tag-earnings { background: #fadbd8; color: #c0392b; }
  .news-item .title { font-size: 14px; font-weight: 600; }
  .news-item .brief { font-size: 12px; color: var(--muted); margin-top: 4px; line-height: 1.6; }
  .data-note { font-size: 11px; color: #bbb; margin-top: 10px; font-style: italic; text-align: right; }
  .news-src { font-size: 11px; color: #bbb; margin-top: 4px; text-align: left; font-style: italic; }
  .disclaimer { text-align: center; font-size: 11px; color: #bbb; padding: 20px 0 10px; border-top: 1px solid var(--border); margin-top: 8px; line-height: 1.8; }
</style>
</head>
<body>
<div class="container">
<div class="header"><h1>金融产业链日报</h1><div class="date">2026-08-07</div></div>

<div class="card">
  <h2>一、行业行情与指标</h2>
  <h3>行情</h3>
  <table>
    <thead><tr><th style="text-align:left;padding-left:12px">板块</th><th>指数代码</th><th>最新点位</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead>
    <tbody>''')

for s in sectors:
    parts.append(f'<tr><td style="text-align:left;padding-left:12px;font-weight:600">{s["name"]}</td><td style="color:var(--muted);font-size:12px">{s["code"]}</td><td>{px(s["price"])}</td><td class="{cls(s["day_chg"])}">{pct(s["day_chg"])}</td><td class="{cls(s["d5_chg"])}">{pct(s["d5_chg"])}</td><td class="{cls(s["d180_chg"])}">{pct(s["d180_chg"])}</td></tr>')

parts.append('</tbody></table><h3>股息率</h3><div class="metric-row">')
div_data = [('银行', sectors[0]['div_yield']), ('证券', sectors[1]['div_yield']), ('保险', sectors[2]['div_yield'])]
for nm, v in div_data:
    parts.append(f'<div class="metric-item"><div class="label">{nm}</div><div class="value">{pct2(v)}</div></div>')
parts.append('</div><h3>换手率（近一周 / 近一年）</h3><div class="metric-row">')
to_data = [('银行', sectors[0]['turnover']), ('证券', sectors[1]['turnover']), ('保险', sectors[2]['turnover'])]
for nm, v in to_data:
    ratio = v if v is not None else 0
    if ratio > 1.05:
        sub = '高于 近一年均值'
    elif ratio < 0.95:
        sub = '低于 近一年均值'
    else:
        sub = f'≈ 近一年均值的 {ratio*100:.0f}%'
    parts.append(f'<div class="metric-item"><div class="label">{nm}</div><div class="value">{to(v)}</div><div class="sub">{sub}</div></div>')
parts.append('</div><div class="data-note">数据来源：Wind、同花顺 iFind</div></div>')

# Card 2: domestic news
parts.append('''
<div class="card">
  <h2>二、国内动态</h2>
  <div class="news-item">
    <span class="tag tag-rate">货币政策</span>
    <span class="title">中阿续签双边本币互换协议：规模1300亿元人民币/28万亿阿根廷比索，有效期五年</span>
    <div class="brief">8月6日，经国务院批准，中国人民银行与阿根廷中央银行续签双边本币互换协议，规模维持1300亿元人民币/28万亿阿根廷比索，有效期五年，经双方同意可展期。央行表示此举有助于进一步深化两国金融合作，促进双边经贸往来，维护金融市场稳定。阿根廷正推进经济改革，互换协议为中资企业在阿贸易结算提供人民币流动性支撑。</div>
    <div class="news-src">来源：中国人民银行、新华社、人民日报</div>
  </div>
  <div class="news-item">
    <span class="tag tag-company">重点公司</span>
    <span class="title">中信证券完成160亿元H股定增：中信金控全额认购，持股升至23.96%，全部留存境外用于国际化业务</span>
    <div class="brief">8月6日，中信证券公告完成向特定对象发行H股，第一大股东中信金控以23.13港元/股全额认购约8.04亿股，募资总额160亿元人民币（换汇约185.90亿港元），扣除费用后净额约184.13亿港元。中信金控持股比例由19.84%增至23.96%，新H股设48个月限售期。资金全部留存境外，主要用于对全资子公司中信证券国际增资不超过160亿元，发展跨境及衍生品资本中介业务。A股现价对应26年PB约1.35x（近十年中位数1.49x）。</div>
    <div class="news-src">来源：中信证券公告、公司官网</div>
  </div>
  <div class="news-item">
    <span class="tag tag-reg">保险行业</span>
    <span class="title">内地对香港保单收益开征20%个税，友邦跌5.92%保诚跌4.57%，保监局回应"相关要求一直存在"</span>
    <div class="brief">据财新报道，内地税务部门已开始对香港保险保单分红及预缴保费利息收益征收20%个人所得税，北京、杭州已有个案（最早可追溯至2025年）。CRS涉税信息自动交换机制使征管成为可能。受此冲击，8月6日友邦保险跌5.92%（盘中一度跌超9.7%），保诚跌4.57%，汇丰跌2.28%，渣打跌1.54%。香港保监局回应称"中国居民就境外投资收益依法申报缴税的要求一直存在，市场不用过度解读"。花旗认为市场反应过度，征税个案属零星非全国性；瑞银/高盛指出即使按20%征税，香港分红保单演示回报率（约6%~6.5%）仍远高于内地同类产品（约3%），竞争优势大致完好。</div>
    <div class="news-src">来源：财新、香港保监局、花旗/瑞银/高盛研报</div>
  </div>
  <div class="news-item">
    <span class="tag tag-reg">资本市场</span>
    <span class="title">深交所8月7日完成行情线路广域网切换，量化交易结构重塑：高频策略承压，机房资源重定价</span>
    <div class="brief">继上交所7月31日切换后，深交所8月7日跟进将行情接入从局域网切换为广域网，从物理层面切断机房内网直连的"微秒级"行情前置优势。超高频策略（盘口套利、订单流预测等）面临参数重估与系统改造成本；中低频量化（指数增强、多因子选股等）受影响有限。交易所周边机房"一柜难求"，上交所金桥数据中心标准机柜月租从约7000元涨至约1万元。监管并非禁止量化交易，而是从基础设施端压缩可套利边界，竞争重心从拼机房位置转向拼因子研究与风控能力。</div>
    <div class="news-src">来源：沪深交易所、券商研报</div>
  </div>
</div>''')

# Card 3: AH stocks top/bottom + AH premium
parts.append('''
<div class="card">
  <h2>三、A股/港股金融股涨跌前三</h2>
  <h3>A 股当日涨幅前三</h3>
  <table><thead><tr><th style="text-align:left;padding-left:12px">代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead><tbody>''')
for s in a_day_top: parts.append(row(s))
parts.append('</tbody></table><h3>A 股近120交易日涨幅前三</h3><table><thead><tr><th style="text-align:left;padding-left:12px">代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead><tbody>')
for s in a_180_top: parts.append(row(s))
parts.append('</tbody></table><h3>H 股当日涨幅前三</h3><table><thead><tr><th style="text-align:left;padding-left:12px">代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead><tbody>')
for s in h_day_top: parts.append(row(s))
parts.append('</tbody></table><h3>H 股近120交易日涨幅前三</h3><table><thead><tr><th style="text-align:left;padding-left:12px">代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead><tbody>')
for s in h_180_top: parts.append(row(s))
parts.append(f'</tbody></table><div class="data-note">A 股 125 只，H 股 62 只。数据来源：Wind、同花顺 iFind</div>')

# AH Premium subsection
parts.append(f'''<h3>AH 溢价</h3>
  <div class="metric-row">
    <div class="metric-item"><div class="label">可比对数</div><div class="value">{ah_pair_count}</div></div>
    <div class="metric-item"><div class="label">溢价中位数</div><div class="value" style="color:var(--red)">{ah_median:.2f}%</div></div>
    <div class="metric-item"><div class="label">A溢价 / A折价</div><div class="value">{ah_prem_cnt} / {ah_disc_cnt}</div></div>
  </div>
  <h3>溢价前三（A/H）</h3>
  <table><thead><tr><th style="text-align:left;padding-left:12px">名称</th><th>A股代码</th><th>A股价</th><th>H股代码</th><th>H股价</th><th>AH溢价</th><th>A股日涨幅</th><th>H股日涨幅</th></tr></thead><tbody>''')
for p in ah_top3_premium: parts.append(ah_row(p))
parts.append('</tbody></table><h3>溢价末三（A/H）</h3><table><thead><tr><th style="text-align:left;padding-left:12px">名称</th><th>A股代码</th><th>A股价</th><th>H股代码</th><th>H股价</th><th>AH溢价</th><th>A股日涨幅</th><th>H股日涨幅</th></tr></thead><tbody>')
for p in ah_bot3: parts.append(ah_row(p))
parts.append('</tbody></table><div class="data-note">汇率：1 HKD = 0.864 CNY。数据来源：Wind、同花顺 iFind</div></div>')

# Card 4: GSIB
gsib_day_color = 'var(--red)' if gsib_median_day > 0 else 'var(--green)'
gsib_d5_color = 'var(--red)' if gsib_median_d5 > 0 else 'var(--green)'
parts.append(f'''
<div class="card">
  <h2>四、全球系统重要性金融机构（G-SIFI）</h2>
  <h3>整体表现（27/27）</h3>
  <div class="metric-row">
    <div class="metric-item"><div class="label">日涨跌幅中位数</div><div class="value" style="color:{gsib_day_color}">{pct(gsib_median_day)}</div></div>
    <div class="metric-item"><div class="label">近5交易日涨跌幅中位数</div><div class="value" style="color:{gsib_d5_color}">{pct(gsib_median_d5)}</div></div>
    <div class="metric-item"><div class="label">上涨 / 下跌 / 平家数</div><div class="value">{gsib_up} / {gsib_down} / {gsib_flat}</div></div>
  </div>
  <div class="data-note">数据来源：Wind、Bloomberg</div>
  <h3>日涨跌幅前三</h3>
  <table><thead><tr><th style="text-align:left;padding-left:12px">代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead><tbody>''')
for s in g_day_top: parts.append(row(s))
parts.append('</tbody></table><h3>近120交易日涨跌幅前三</h3><table><thead><tr><th style="text-align:left;padding-left:12px">代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5交易日涨跌</th><th>近120交易日涨跌</th></tr></thead><tbody>')
for s in g_180_top: parts.append(row(s))
parts.append('''</tbody></table>
  <h3>全球动态</h3>
  <div class="news-item">
    <span class="tag tag-rate">利率</span>
    <span class="title">美国7月ADP仅4.4万人远逊预期（预期7万），但沃什准备9月加息言论引发美联储内部分歧公开化</span>
    <div class="brief">8月6日公布的美国7月ADP就业仅增4.4万人（预期7万、前值9.5万），创2月以来最弱。但知情人士透露若未来几周通胀偏热，美联储主席沃什已准备在9月会议上加息。理事库克与票委卡什卡利明确表示"已准备好支持加息"，旧金山联储戴利警告"若通胀持续应尽快而非逐步调整"。CME定价9月加息25bp概率56.9%，10月累计加息50bp概率15.1%。6月PCE仍为3.7%距2%目标尚远，市场聚焦8月7日非农数据。</div>
    <div class="news-src">来源：ADP、Bloomberg、CME FedWatch、Reuters</div>
  </div>
  <div class="news-item">
    <span class="tag tag-reg">大宗商品</span>
    <span class="title">COMEX黄金涨3.74%突破4300美元/盎司创历史新高，铜价逼近历史新高，油价三日跌约11%</span>
    <div class="brief">8月6日COMEX黄金报4308美元/盎司（+3.74%），现货金突破4248美元（+4.1%），创2月以来最大单日涨幅。多重驱动共振：ADP弱就业缓解加息预期+油价回落+美元走弱+央行购金去美元长逻辑。机构第一阶段目标看至4500-4800美元。铜价受刚果（金）禁止铜钴精矿出口+Codelco暂停El Teniente扩产双重供给冲击，LME铜触及14110美元/吨逼近历史新高。油价方面，伊朗与阿曼就霍尔木兹海峡临时通行达成草案（待批），WTI三天累计跌约11%至75美元附近，布伦特79美元上方。</div>
    <div class="news-src">来源：Bloomberg、Reuters、COMEX、LME</div>
  </div>
  <div class="news-item">
    <span class="tag tag-earnings">财报</span>
    <span class="title">美国五大行Q2合计盈利约490亿美元同比+39%，摩根大通净利212亿美元创历史纪录，沃什高利率环境持续提振净息差</span>
    <div class="brief">五家美国GSIB Q2业绩全部大超预期（7月14日公布）：摩根大通净利212亿美元（+41%），股权交易收入60亿美元（+86%）创纪录；高盛净利66.3亿（+78%），股权交易74.2亿（+72%）创纪录；美银净利91亿（+27%），销售与交易71亿（+33%，连续17季增长）；花旗净利58亿（+45%），营收248亿创十年新高；富国净利64亿（+17%）。SpaceX 860亿美元IPO为最大催化。沃什"更高更久"利率立场持续提振银行净息差，但信用风险同步累积——信用卡余额增长而违约率走势将成为下半年关键观察变量。</div>
    <div class="news-src">来源：各公司财报、Bloomberg、Reuters、TipRanks</div>
  </div>
  <div class="news-item">
    <span class="tag tag-reg">跨境金融</span>
    <span class="title">香港保险征税引发全球保险股联动下跌：保诚伦敦盘中暴跌13%，汇丰渣打跌超6.5%，南向资金连续第二日净卖出</span>
    <div class="brief">内地对香港保单收益开征20%个税消息已引发全球保险股连锁反应：保诚伦敦盘中一度暴跌13%，汇丰控股跌6.5%+、渣打集团跌超6.5%。恒指跌1.5%、恒生科技跌2.3%，南向资金连续第二日净卖出18.6亿港元。机构测算境外保险存量累计总投保规模至少3万亿元（港险约占75%），按年化综合收益3.5%计全年理论征税额约210亿元。跨境资本流动监管从额度管控向收益分配环节延伸，离岸保险作为传统资本外流渠道面临结构性收缩。</div>
    <div class="news-src">来源：财新、高盛、花旗、香港保监局</div>
  </div>
</div>

<div class="disclaimer">本报告仅供参考，不构成投资建议。<br>生成时间：2026-08-07</div>
</div>
</body>
</html>''')

html = ''.join(parts)
outpath = r'C:\Users\j2834\Desktop\工作\产品\金融产业链日报\20260807-金融产业链日报.html'
with open(outpath, 'w', encoding='utf-8') as f:
    f.write(html)
print(f"Written to {outpath}")
print(f"Size: {len(html)} chars")
