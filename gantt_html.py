"""Gantt chart RUMAHPLAN (port dari static/gantt.js ke Python, tampilan sama)."""
import math
from html import escape

CSS = """
body{margin:0;font-family:'Plus Jakarta Sans','Segoe UI',sans-serif;background:transparent}
.gx-wrap{overflow-x:auto;border:1px solid #e5eaf0;border-radius:14px;background:#fff;padding:14px 16px 10px}
.gx-board{display:flex;gap:28px;min-width:max-content}
.gx-labels{flex:0 0 auto;padding-top:48px}
.gx-labels div{height:40px;line-height:40px;text-align:right;padding-right:6px;font-size:14px;color:#334155;font-weight:500}
.gx-labels div.k{color:#e11d48;font-weight:800}
.gx-chart{flex:0 0 auto}
.gx-title{text-align:center;font-weight:700;font-size:15px;color:#0f172a;height:22px;line-height:22px}
.gx-axis{position:relative;height:24px;border-bottom:1.5px solid #475569}
.gx-axis span{position:absolute;top:2px;transform:translateX(-50%);font-size:11px;color:#475569}
.gx-body{position:relative}
.gx-row{position:relative;height:40px}
.gx-row:nth-child(odd){background-color:#f8fafc}
.gx-grid{position:absolute;inset:0;pointer-events:none}
.gx-bar{position:absolute;top:7px;height:26px;border-radius:2px}
.gx-bar.awal{background:#3b82f6}.gx-bar.akhir{background:#f59e0b}.gx-bar.sim{background:#8b5cf6}.gx-bar.kritis{background:#e11d48}
.gx-bar.tunda{background:#f59e0b;outline:2px solid #92400e}
.gx-legend{display:flex;flex-wrap:wrap;gap:22px;margin-top:14px;font-size:14px;color:#334155}
.gx-legend i{display:inline-block;width:16px;height:16px;border-radius:4px;vertical-align:-3px;margin-right:8px}
"""

def _f(v):
    return round(float(v) * 100) / 100

def board(rows, charts, avail=1050, label_crit='critical'):
    rows = sorted(rows, key=lambda r: r['code'])
    total = 0
    for r in rows:
        for c in charts:
            total = max(total, float(r[c['e']]))
    tmax = math.ceil(total - 1e-9)
    n = len(charts)
    U = max(5, min(22, math.floor((avail - 28 * (n - 1)) / n / max(tmax, 1))))
    W = tmax * U
    step = 1 if U >= 18 else (2 if U >= 10 else 5)
    lab = '<div class="gx-labels">' + ''.join(
        f'<div class="{"k" if r.get(label_crit) else ""}">{escape(r["code"])}</div>' for r in rows) + '</div>'
    def chart(c):
        ticks = ''.join(f'<span style="left:{i*U}px">{i}</span>' for i in range(0, tmax + 1, step))
        grid = f'background-image:repeating-linear-gradient(to right,#e2e8f0 0,#e2e8f0 1px,transparent 1px,transparent {U}px)'
        body = []
        for r in rows:
            cls = c['cls']
            if c.get('crit') and r.get(c['crit']): cls = 'kritis'
            if c.get('delayed') and r['code'] == c['delayed']: cls = 'tunda'
            s, e = float(r[c['s']]), float(r[c['e']])
            body.append(f'<div class="gx-row"><div class="gx-grid" style="{grid}"></div><div class="gx-bar {cls}" '
                        f'style="left:{s*U}px;width:{max((e-s)*U,2)}px" title="{escape(r["code"])} · {escape(str(r.get("name","")))}: '
                        f'mulai {_f(s)} – selesai {_f(e)}"></div></div>')
        return (f'<div class="gx-chart" style="width:{W+1}px"><div class="gx-title">{escape(c["title"])}</div>'
                f'<div class="gx-axis">{ticks}</div><div class="gx-body">{"".join(body)}</div></div>')
    return f'<div class="gx-wrap"><div class="gx-board">{lab}{"".join(chart(c) for c in charts)}</div></div>', len(rows)

def page(rows, charts, legend, **kw):
    """Kembalikan (html, tinggi_px) untuk st.components.v1.html."""
    b, n = board(rows, charts, **kw)
    leg = '<div class="gx-legend">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in legend) + '</div>'
    return f'<style>{CSS}</style>{b}{leg}', n * 40 + 48 + 22 + 24 + 90

CHARTS_AWAL_AKHIR = [
    {'title': 'Jadwal Awal (ES–EF)', 's': 'es', 'e': 'ef', 'cls': 'awal', 'crit': 'critical'},
    {'title': 'Jadwal Akhir (LS–LF)', 's': 'ls', 'e': 'lf', 'cls': 'akhir', 'crit': 'critical'},
]
LEGEND_AA = [('#12805a', 'Jadwal Awal (ES&ndash;EF)'), ('#f59e0b', 'Jadwal Akhir (LS&ndash;LF)'), ('#e11d48', 'Aktivitas Kritis')]
LEGEND_SIM = [('#3b82f6', 'Jadwal Awal'), ('#8b5cf6', 'Jadwal Setelah Terlambat'), ('#f59e0b', 'Aktivitas yang Terlambat'), ('#e11d48', 'Aktivitas Kritis')]
