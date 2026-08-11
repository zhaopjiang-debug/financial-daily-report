"""
金融产业链日报自动生成脚本
用法: python generate.py [YYYYMMDD，默认今天]

数据源: 产业链日报数据.xlsx
输出: {日期}-金融产业链日报.html
"""

import sys
import json
import subprocess
import os
from datetime import datetime, timedelta
from pathlib import Path

REPORT_DIR = Path(r"C:\Users\j2834\Desktop\工作\产品\金融产业链日报")
DATA_DIR = Path(r"C:\Users\j2834\Desktop\工作\产品\金融主题")
XLSX_FILE = DATA_DIR / "产业链日报数据.xlsx"

def read_xlsx(date_str):
    """读xlsx三个sheet，统一化为generate_html期望的字段名"""
    import openpyxl
    wb = openpyxl.load_workbook(XLSX_FILE, data_only=True)

    def sheet_to_rows(ws):
        """Return (headers, data_rows) — finds first non-None header row"""
        all_rows = list(ws.iter_rows(values_only=True))
        header_row_idx = 0
        for i, r in enumerate(all_rows):
            if r and any(c is not None for c in r):
                header_row_idx = i
                break
        headers = [c for c in all_rows[header_row_idx]]
        rows = []
        for row in all_rows[header_row_idx + 1:]:
            if row and any(c is not None for c in row):
                rows.append(dict(zip(headers, row)))
        return headers, rows

    data = {}
    for name in wb.sheetnames:
        ws = wb[name]

        if name == "AH个股":
            # Dual-column (A股 cols 0-5 | H股 cols 8-13). Process raw rows to avoid duplicate header key collision.
            all_rows = list(ws.iter_rows(values_only=True))
            # find header row
            h_idx = 0
            for i, r in enumerate(all_rows):
                if r and any(c is not None for c in r):
                    h_idx = i
                    break
            ah_rows = []
            for row in all_rows[h_idx + 1:]:
                if not row or all(c is None for c in row):
                    continue
                vals = list(row)
                a_vals = vals[:6]
                h_vals = vals[8:14] if len(vals) >= 14 else []
                if len(a_vals) < 6 or a_vals[0] is None:
                    continue
                ah_rows.append({
                    "A股代码": a_vals[0], "A股名称": a_vals[1], "A股最新价": a_vals[2],
                    "A股日涨跌幅": a_vals[3], "A股近5日涨跌": a_vals[4], "A股近180日涨跌": a_vals[5],
                    "H股代码": h_vals[0] if len(h_vals) > 0 else None,
                    "H股名称": h_vals[1] if len(h_vals) > 1 else None,
                    "H股最新价": h_vals[2] if len(h_vals) > 2 else None,
                    "H股日涨跌幅": h_vals[3] if len(h_vals) > 3 else None,
                    "H股近5日涨跌": h_vals[4] if len(h_vals) > 4 else None,
                    "H股近180日涨跌": h_vals[5] if len(h_vals) > 5 else None,
                })
            data[name] = ah_rows
            continue

        headers, rows = sheet_to_rows(ws)

        if name == "行情":
            # Map to expected field names in generate_html
            data[name] = [{
                "板块": r.get("板块"), "指数代码": r.get("指数代码"),
                "最新点位": r.get("最新点位"), "日涨跌幅": r.get("日涨跌幅"),
                "近5日涨跌": r.get("近5交易日涨跌"), "近180日涨跌": r.get("近120交易日涨跌"),
                "股息率": r.get("股息率"), "换手率": r.get("换手率近一周与近一年比值"),
            } for r in rows]
        elif name == "GSIB":
            # Map 近120 → 近180
            data[name] = [{
                "代码": r.get("代码"), "名称": r.get("名称"), "最新价": r.get("最新价"),
                "日涨跌幅": r.get("日涨跌幅"), "近5日涨跌": r.get("近5交易日涨跌"),
                "近180日涨跌": r.get("近120交易日涨跌"),
            } for r in rows]
        else:
            data[name] = rows

    return data

def parse_date_args():
    if len(sys.argv) > 1:
        d = sys.argv[1]
        return d, f"{d[:4]}-{d[4:6]}-{d[6:]}"
    now = datetime.now()
    d = now.strftime("%Y%m%d")
    display = now.strftime("%Y-%m-%d")
    return d, display

def generate_html(date_str, date_display, data, news_items):
    """生成HTML日报"""

    # --- 行情板块 ---
    hangqing = data.get("行情", [])

    # --- AH个股 ---
    ah = data.get("AH个股", [])
    ah_sorted_day = sorted([r for r in ah if r.get("A股日涨跌幅") is not None],
                            key=lambda r: r.get("A股日涨跌幅", 0) or 0, reverse=True)
    ah_top3 = ah_sorted_day[:3]
    ah_sorted_180 = sorted([r for r in ah if r.get("A股近180日涨跌") is not None],
                            key=lambda r: r.get("A股近180日涨跌", 0) or 0, reverse=True)
    ah_top3_180 = ah_sorted_180[:3]

    h_sorted_day = sorted([r for r in ah if r.get("H股日涨跌幅") is not None],
                           key=lambda r: r.get("H股日涨跌幅", 0) or 0, reverse=True)
    h_top3 = h_sorted_day[:3]

    # --- GSIB ---
    gsib = data.get("GSIB", [])
    gsib_valid = [r for r in gsib if r.get("日涨跌幅") is not None]
    gsib_ups = [r for r in gsib_valid if (r.get("日涨跌幅") or 0) > 0]
    gsib_downs = [r for r in gsib_valid if (r.get("日涨跌幅") or 0) <= 0]
    gsib_sorted = sorted(gsib_valid, key=lambda r: r.get("日涨跌幅", 0) or 0, reverse=True)
    gsib_top3 = gsib_sorted[:3]

    # 中位数
    if gsib_valid:
        chgs = sorted([r.get("日涨跌幅", 0) or 0 for r in gsib_valid])
        mid = len(chgs) // 2
        median = chgs[mid]
    else:
        median = 0

    def fmt(v):
        if v is None: return "—"
        if isinstance(v, float):
            return f"{v:+.2f}%"
        return f"{v}"

    def fmt_color(v):
        cls = "up" if (v or 0) > 0 else "down"
        s = fmt(v)
        return f'<span class="{cls}">{s}</span>' if v is not None else s

    def fmt_price(v):
        if v is None: return "—"
        if isinstance(v, float):
            return f"{v:.2f}"
        return str(v)

    def fmt_point(v):
        if v is None: return "—"
        if isinstance(v, float):
            return f"{v:,.2f}"
        return str(v)

    def fmt_ratio(v):
        if v is None: return "—"
        if isinstance(v, float):
            return f"{v:.2%}"
        return str(v)

    def row_cells(d, keys):
        return "".join(f"<td>{fmt_price(d.get(k))}</td>" for k in keys)

    # 新闻
    news_html = ""
    if news_items:
        for n in news_items[:8]:
            tag_class = {"利率/汇率": "tag-rate", "监管政策": "tag-reg",
                         "公司动态": "tag-company", "财报业绩": "tag-earnings"}.get(n.get("tag", ""), "tag-company")
            news_html += f'''<div class="news-item"><span class="tag {tag_class}">{n['tag']}</span><span class="title">{n['title']}</span><div class="brief">{n.get('brief','')}</div></div>\n'''
    else:
        news_html = '<p style="color:var(--muted);font-size:13px;">今日暂无明显新闻</p>'

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>金融产业链日报 — {date_display}</title>
<style>
  :root {{ --red: #e74c3c; --green: #27ae60; --bg: #f5f6fa; --card: #fff; --text: #2c3e50; --muted: #7f8c8d; --border: #e0e4e8; --accent: #1a5276; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, "Microsoft YaHei", "PingFang SC", sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; }}
  .container {{ max-width: 960px; margin: 0 auto; padding: 24px 16px; }}
  .header {{ text-align: center; padding: 32px 0 24px; border-bottom: 3px solid var(--accent); margin-bottom: 24px; }}
  .header h1 {{ font-size: 26px; font-weight: 700; color: var(--accent); letter-spacing: 2px; }}
  .header .date {{ font-size: 14px; color: var(--muted); margin-top: 6px; }}
  .card {{ background: var(--card); border-radius: 10px; box-shadow: 0 1px 4px rgba(0,0,0,.06); padding: 20px 24px; margin-bottom: 20px; }}
  .card h2 {{ font-size: 17px; font-weight: 700; color: var(--accent); border-left: 4px solid var(--accent); padding-left: 10px; margin-bottom: 16px; }}
  .card h3 {{ font-size: 14px; font-weight: 600; color: #555; margin: 18px 0 8px; }}
  .card h3:first-of-type {{ margin-top: 0; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th {{ background: #f0f3f8; text-align: center; padding: 7px 5px; font-weight: 600; color: #555; font-size: 12px; }}
  td {{ text-align: center; padding: 6px 5px; border-bottom: 1px solid var(--border); }}
  tr:last-child td {{ border-bottom: none; }}
  .up {{ color: var(--red); font-weight: 600; }}
  .down {{ color: var(--green); font-weight: 600; }}
  .metric-row {{ display: flex; gap: 16px; flex-wrap: wrap; }}
  .metric-item {{ flex: 1; min-width: 140px; background: #f8f9fb; border-radius: 8px; padding: 14px 16px; text-align: center; }}
  .metric-item .label {{ font-size: 12px; color: var(--muted); margin-bottom: 4px; }}
  .metric-item .value {{ font-size: 20px; font-weight: 700; color: var(--text); }}
  .metric-item .sub {{ font-size: 11px; color: var(--muted); margin-top: 2px; }}
  .news-item {{ padding: 10px 0; border-bottom: 1px dashed var(--border); }}
  .news-item:last-child {{ border-bottom: none; }}
  .news-item .tag {{ display: inline-block; font-size: 11px; padding: 1px 8px; border-radius: 3px; margin-right: 8px; font-weight: 600; vertical-align: middle; }}
  .tag-rate {{ background: #fdebd0; color: #b9770e; }}
  .tag-reg {{ background: #d5f5e3; color: #1e8449; }}
  .tag-company {{ background: #d6eaf8; color: #2471a3; }}
  .tag-earnings {{ background: #fadbd8; color: #c0392b; }}
  .news-item .title {{ font-size: 14px; font-weight: 600; }}
  .news-item .brief {{ font-size: 12px; color: var(--muted); margin-top: 4px; line-height: 1.6; }}
  .data-note {{ font-size: 11px; color: #bbb; margin-top: 10px; font-style: italic; text-align: right; }}
  .news-src {{ font-size: 11px; color: #bbb; margin-top: 4px; text-align: left; font-style: italic; }}
  .disclaimer {{ text-align: center; font-size: 11px; color: #bbb; padding: 20px 0 10px; border-top: 1px solid var(--border); margin-top: 8px; line-height: 1.8; }}
</style>
</head>
<body>
<div class="container">
<div class="header"><h1>金融产业链日报</h1><div class="date">{date_display}</div></div>

<div class="card">
  <h2>一、行业行情与指标</h2>
  <h3>行情</h3>
  <table>
    <tr><th>板块</th><th>最新点位</th><th>日涨跌幅</th><th>近5日</th><th>近180日</th><th>股息率</th><th>换手率</th></tr>
'''
    for r in hangqing:
        html += f'''    <tr><td>{r.get('板块','')}</td><td>{fmt_point(r.get('最新点位'))}</td>{fmt_color(r.get('日涨跌幅'))}<td>{fmt(r.get('近5日涨跌'))}</td><td>{fmt(r.get('近180日涨跌'))}</td><td>{fmt_ratio(r.get('股息率'))}</td><td>{fmt_price(r.get('换手率'))}</td></tr>\n'''

    html += '''  </table>
</div>

<div class="card">
  <h2>二、AH金融个股</h2>
  <h3>A股 日涨幅前三</h3>
  <table>
    <tr><th>代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5日</th><th>近180日</th></tr>
'''
    for r in ah_top3:
        html += f'''    <tr>{row_cells(r, ['A股代码','A股名称','A股最新价'])}{fmt_color(r.get('A股日涨跌幅'))}<td>{fmt(r.get('A股近5日涨跌'))}</td><td>{fmt(r.get('A股近180日涨跌'))}</td></tr>\n'''

    html += '''  </table>
  <h3>A股 近180日涨幅前三</h3>
  <table>
    <tr><th>代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5日</th><th>近180日</th></tr>
'''
    for r in ah_top3_180:
        html += f'''    <tr>{row_cells(r, ['A股代码','A股名称','A股最新价'])}{fmt_color(r.get('A股日涨跌幅'))}<td>{fmt(r.get('A股近5日涨跌'))}</td><td>{fmt(r.get('A股近180日涨跌'))}</td></tr>\n'''

    html += '''  </table>
  <h3>H股 日涨幅前三</h3>
  <table>
    <tr><th>代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5日</th><th>近180日</th></tr>
'''
    for r in h_top3:
        html += f'''    <tr>{row_cells(r, ['H股代码','H股名称','H股最新价'])}{fmt_color(r.get('H股日涨跌幅'))}<td>{fmt(r.get('H股近5日涨跌'))}</td><td>{fmt(r.get('H股近180日涨跌'))}</td></tr>\n'''

    html += '''  </table>
</div>

<div class="card">
  <h2>三、全球系统重要性金融机构（GSIB）</h2>
'''
    html += f'''  <div class="metric-row">
    <div class="metric-item"><div class="label">上涨家数</div><div class="value">{len(gsib_ups)}</div></div>
    <div class="metric-item"><div class="label">下跌家数</div><div class="value">{len(gsib_downs)}</div></div>
    <div class="metric-item"><div class="label">涨跌幅中位数</div><div class="value">{median:+.2f}%</div></div>
  </div>
  <h3>日涨幅前三</h3>
  <table>
    <tr><th>代码</th><th>名称</th><th>最新价</th><th>日涨跌幅</th><th>近5日</th><th>近180日</th></tr>
'''
    for r in gsib_top3:
        html += f'''    <tr>{row_cells(r, ['代码','名称','最新价'])}{fmt_color(r.get('日涨跌幅'))}<td>{fmt(r.get('近5日涨跌'))}</td><td>{fmt(r.get('近180日涨跌'))}</td></tr>\n'''

    html += '''  </table>
</div>

<div class="card">
  <h2>四、新闻动态</h2>
'''
    html += news_html
    html += '</div>\n\n<div class="disclaimer">数据来源：产业链日报数据<br>仅供参考，不构成投资建议</div>\n</div>\n</body>\n</html>'

    return html

def update_index(report_dir):
    """更新index.html中的文件列表"""
    html_files = sorted([f.stem for f in report_dir.glob("20*-金融产业链日报.html")])
    files_js = json.dumps(html_files)
    index_path = report_dir / "index.html"

    if index_path.exists():
        content = index_path.read_text(encoding="utf-8")
        import re
        content = re.sub(r'const FILES = \[.*?\];', f'const FILES = {files_js};', content, flags=re.DOTALL)
        index_path.write_text(content, encoding="utf-8")

def deploy():
    """Deploy via git push (Cloudflare Pages auto-deploys from GitHub)"""
    print("⏭️ 跳过 wrangler 部署（使用 git push 自动部署）")
    return True

def main():
    date_str, date_display = parse_date_args()

    if not XLSX_FILE.exists():
        print(f"❌ 数据源不存在: {XLSX_FILE}")
        sys.exit(1)

    print(f"📊 生成日报: {date_display}")
    data = read_xlsx(date_str)

    # news_items 需要外部传入，这里留空
    news_items = []

    html = generate_html(date_str, date_display, data, news_items)

    output = REPORT_DIR / f"{date_str}-金融产业链日报.html"
    output.write_text(html, encoding="utf-8")
    print(f"✅ 已保存: {output}")

    print("✅ 数据已刷新，请手动 git commit & push 部署")

if __name__ == "__main__":
    main()
