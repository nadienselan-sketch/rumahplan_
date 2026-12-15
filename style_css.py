"""CSS RUMAHPLAN untuk Streamlit — warna dan gaya mengikuti style.css asli."""

ICONS = [
 '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
 '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
 '<path d="M9 6h12M9 12h12M9 18h12"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
 '<circle cx="5" cy="12" r="2.5"/><circle cx="19" cy="5" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M7.3 11 16.7 6M7.3 13l9.4 5"/>',
 '<path d="M12 3 21 12 12 21 3 12z"/><path d="M12 8v8M8 12h8"/>',
 '<path d="M3 17c3 0 3-10 6-10s3 10 6 10 3-6 6-6"/>',
 '<path d="M3 5h10M7 12h13M5 19h9"/>',
 '<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/>',
 '<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
]

def _uri(body, color):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2" '
           'stroke-linecap="round" stroke-linejoin="round">%s</svg>') % (color, body)
    return "url(\"data:image/svg+xml;utf8," + svg.replace('#', '%23').replace('"', "'") + "\")"

def nav_icon_css():
    out = []
    for i, body in enumerate(ICONS):
        sel = 'section[data-testid="stSidebar"] .st-key-nav_%d button' % i
        out.append(f'{sel}::before{{background-image:{_uri(body, "#b7c9d9")}!important}}')
        out.append(f'{sel}[kind="primary"]::before,{sel}[data-testid="stBaseButton-primary"]::before{{background-image:{_uri(body, "#ffffff")}!important}}')
    return ''.join(out)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--ink:#0f1f2e;--ink2:#3d4f61;--muted:#6b7c8d;--line:#e3e9ee;--bg:#f2f5f7;--card:#fff;--brand:#0d9488;--brand-d:#0f766e;--brand-l:#e0f5f2;--accent:#f59e0b;--nav:#0b1b2b;--nav2:#13293d;--nav-ink:#a9bccd;--danger:#e5484d;--danger-l:#fdecec;--ok:#16a068;--ok-l:#e5f6ee;--r:16px;--shadow:0 1px 2px rgba(15,31,46,.04),0 6px 20px rgba(15,31,46,.05)}
html,body,[class*="css"],.stApp,.stMarkdown,button,input,textarea,select{font-family:'Plus Jakarta Sans','Segoe UI',sans-serif!important}
.stApp{background:var(--bg)}
#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"]{visibility:hidden;height:0}
header[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1480px;padding:1.2rem 2.2rem 1.5rem!important}
/* sidebar */
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#0b1b2b 0%,#0e2236 100%);width:264px!important}
section[data-testid="stSidebar"]>div{padding-top:0}
section[data-testid="stSidebar"] *{color:#fff}
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding:1.4rem 1rem 1rem}
.brand{display:flex;gap:12px;align-items:center;padding:4px 8px 26px}
.brand-icon{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,#14b8a6,#0d9488);display:grid;place-items:center;box-shadow:0 6px 16px rgba(20,184,166,.35);color:#fff}
.brand-icon svg{width:22px;height:22px}
.brand b{display:block;font-size:15px;font-weight:800;letter-spacing:1.4px;color:#fff}
.brand small{display:block;color:var(--nav-ink)!important;font-size:10px;margin-top:3px;letter-spacing:.3px}
.nav-label{font-size:10px;letter-spacing:1.6px;font-weight:700;color:#5f7890!important;padding:0 12px 10px}
.sidebar-bottom{margin-top:28px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.07);border-radius:14px;padding:14px;display:grid;grid-template-columns:auto 1fr;column-gap:12px;align-items:center}
.mini-house{grid-row:span 2;width:38px;height:38px;border-radius:11px;background:rgba(45,212,191,.14);color:#2dd4bf!important;display:grid;place-items:center}
.mini-house svg{width:20px;height:20px;stroke:#2dd4bf}
.sidebar-bottom b{font-size:13px}.sidebar-bottom small{color:var(--nav-ink)!important;font-size:11px}
/* topbar & heads */
.topbar{display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.86);border:1px solid var(--line);border-radius:14px;padding:12px 22px;margin-bottom:22px}
.eyebrow{font-size:10px;letter-spacing:1.6px;font-weight:700;color:var(--brand)}
.top-title{font-weight:700;font-size:15px;margin-top:4px;color:var(--ink)}
.user-chip{display:flex;align-items:center;gap:10px;color:var(--ink2);font-size:12px;font-weight:600;background:#fff;border:1px solid var(--line);border-radius:30px;padding:5px 14px 5px 5px}
.avatar{width:30px;height:30px;border-radius:50%;background:linear-gradient(135deg,#14b8a6,#0d9488);color:#fff;display:grid;place-items:center;font-weight:700}
.page-head{margin-bottom:18px}
.page-head h1{font-size:28px;font-weight:800;letter-spacing:-.4px;margin:6px 0 4px;padding:0;color:var(--ink)}
.page-head p,.panel-head p{margin:0;color:var(--muted);font-size:12.5px}
/* cards */
.panel,.stat-card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--shadow)}
.panel{padding:22px;margin-bottom:18px}
.panel h3{font-size:15px;font-weight:700;margin:0 0 6px;padding:0;color:var(--ink)}
.panel-head{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:14px}
div[data-testid="stVerticalBlockBorderWrapper"]:has(> div > div > div[data-testid="stVerticalBlock"]){border-radius:var(--r)}
div[data-testid="stForm"],div[data-testid="stVerticalBlockBorderWrapper"]>div[data-testid="stVerticalBlock"]{border-radius:var(--r)}
div[data-testid="stForm"]{background:#fff;border:1px solid var(--line);box-shadow:var(--shadow);padding:22px}
.stats-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-bottom:18px}
.stats-grid.compact{grid-template-columns:repeat(3,1fr)}
.stat-card{position:relative;padding:20px;min-height:132px;display:flex;flex-direction:column;align-items:flex-start;gap:5px;overflow:hidden}
.stat-card::after{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--brand)}
.stat-card.purple::after{background:#7c5cd6}.stat-card.orange::after{background:var(--accent)}.stat-card.green::after{background:var(--ok)}
.stat-card>span{color:var(--muted);font-size:11.5px;font-weight:600}
.stat-card strong{font-size:28px;font-weight:800;letter-spacing:-.5px;color:var(--ink)}
.stat-card strong em{font-size:12px;font-style:normal;font-weight:500;color:var(--muted)}
.stat-card small{font-size:10.5px;color:#8b9aa8}
.stat-icon{width:36px;height:36px;border-radius:11px;display:grid;place-items:center;margin-bottom:4px;font-size:17px}
.blue{background:var(--brand-l);color:var(--brand-d)}.purple .stat-icon{background:#efeaff;color:#6d4fc2}.orange .stat-icon{background:#fff3dc;color:#c27803}.green .stat-icon{background:var(--ok-l);color:var(--ok)}
.welcome{position:relative;background:linear-gradient(120deg,#0b1b2b 0%,#0f4c4a 55%,#0d9488 100%);border-radius:var(--r);color:#fff;padding:28px 30px;display:flex;justify-content:space-between;align-items:center;overflow:hidden;box-shadow:var(--shadow);min-height:100%}
.welcome::after{content:"";position:absolute;right:-60px;top:-80px;width:260px;height:260px;border-radius:50%;background:rgba(255,255,255,.07)}
.welcome>div{position:relative;z-index:1}
.welcome-tag{display:inline-block;font-size:9.5px;letter-spacing:1.6px;color:#99f6e4;font-weight:700;background:rgba(255,255,255,.12);padding:5px 10px;border-radius:20px}
.welcome h2{font-size:23px;font-weight:800;margin:14px 0 8px;letter-spacing:-.3px;color:#fff;padding:0}
.welcome p{color:#cdeae6;margin:0;font-size:12.5px;line-height:1.6;max-width:560px}
.welcome-meta{font-size:11.5px;color:#d4f1ed;margin-top:18px;display:inline-block;background:rgba(255,255,255,.1);padding:8px 14px;border-radius:10px}
.welcome-meta i{padding:0 7px;opacity:.6}
.welcome-mark{font-size:100px;color:rgba(255,255,255,.12);padding-right:10px;line-height:1}
.prob-number{font-size:44px;font-weight:800;letter-spacing:-1px;color:var(--brand-d);margin:6px 0 12px}.prob-number small{font-size:20px}
.progress{height:9px;border-radius:10px;background:#e8eef1;overflow:hidden}.progress span{display:block;height:100%;background:linear-gradient(90deg,#14b8a6,#0d9488);border-radius:10px}
.muted{color:var(--muted);font-size:11.5px;line-height:1.65}
.note{background:#f2f7f7;border-left:3px solid var(--brand);border-radius:8px;padding:11px 13px;color:var(--ink2);font-size:11.5px;margin-top:14px;line-height:1.5}
.path-line{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:14px 0}
.path-line span{background:var(--danger-l);color:#c93a40;border:1px solid #f7cfd1;padding:7px 12px;border-radius:9px;font-weight:700;font-size:11.5px}
.path-line b{color:#a7b3bf}
.pill{display:inline-block;border-radius:20px;padding:5px 11px;font-size:10px;font-weight:700}
.pill.critical{background:var(--danger-l);color:#c93a40}.pill.normal{background:var(--ok-l);color:#12805a}
/* tabel */
.table-wrap{overflow-x:auto}
table.rp{border-collapse:collapse;width:100%;font-size:12px;white-space:nowrap}
table.rp th{text-align:left;color:var(--muted);background:#f6f9fa;font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.6px;padding:13px 12px;border:0}
table.rp td{padding:13px 12px;border-bottom:1px solid #edf1f4;color:var(--ink2)}
table.rp td b{color:var(--brand-d)}
table.rp tbody tr:hover{background:#fafcfc}
table.rp tr.critical-row{background:#fff8f8}
table.rp.center th,table.rp.center td{text-align:center}
table.rp.center td:nth-child(2),table.rp.center th:nth-child(2){text-align:left}
/* PERT */
.pert-main{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:28px;margin-bottom:22px;box-shadow:var(--shadow)}
.pert-title{display:inline-flex;align-items:center;gap:10px;font-size:25px;font-weight:750;color:var(--ink);margin:0 0 6px}
.pert-title svg{width:28px;height:28px;color:var(--brand)}
.pert-subtitle{color:var(--muted);font-size:14px;line-height:1.8}.pert-formula{color:var(--brand-d);font-weight:650}
.pert-probability{background:#f4f8f8;border:1px solid #e3eeee;border-radius:17px;padding:24px;margin-top:25px}
.pert-probability h3{font-size:20px;color:var(--ink);margin:0 0 18px;padding:0}
.pert-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.pert-stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:15px}
.pert-stat span{display:block;color:var(--muted);font-size:13px;margin-bottom:6px}.pert-stat strong{font-size:22px;color:var(--ink)}
.pert-result{background:linear-gradient(120deg,#0b1b2b 0%,#0f766e 60%,#0d9488 100%);border-radius:16px;color:#fff;padding:21px;margin-top:15px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.pert-result-label{color:#ccfbf1;font-size:13px;font-weight:750}.pert-z{font-size:20px;font-family:monospace!important;margin-top:9px;line-height:1.5;color:#fff}
.pert-percent{text-align:right;color:#facc15;font-size:38px;font-weight:800;white-space:nowrap}
.pert-note{color:var(--muted);font-size:12px;line-height:1.6;margin-top:16px}
.pert-pill{display:inline-block;border-radius:30px;padding:5px 12px;font-size:12px;font-weight:700;white-space:nowrap}
.pert-critical{background:var(--danger-l);color:#c93a40}.pert-normal{background:var(--ok-l);color:#12805a}
.te{font-weight:750;color:var(--brand-d)!important}
/* simulasi */
.sim-verdict{border-radius:14px;padding:16px 20px;margin:18px 0;font-size:13px;line-height:1.6;border:1px solid}
.sim-verdict strong{display:block;font-size:14.5px;margin-bottom:4px}
.sim-verdict.ok{background:var(--ok-l);color:#12805a;border-color:#c5ead9}.sim-verdict.bad{background:var(--danger-l);color:#b8343a;border-color:#f7cfd1}
.scen{background:#f4f8f8;border:1px solid #e3eeee;padding:16px;border-radius:12px;min-height:150px}
.scen b{font-size:12px;color:var(--brand-d)}.scen p{font-size:11.5px;color:var(--muted);line-height:1.6;margin:8px 0 0}
/* laporan */
.rep-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-bottom:22px}
.rep-card{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:18px 20px}
.rep-card span{display:block;font-size:13px;color:#475569;font-weight:600;margin-bottom:8px}.rep-card strong{font-size:22px;font-weight:800;line-height:1.35}
.c-indigo{color:#0b472b}.c-red{color:#dc2626;font-size:16px!important}.c-green{color:#059669}
.rep-table-box{background:#fff;border:1px solid #e2e8f0;border-radius:14px;overflow-x:auto;margin-bottom:22px}
.rep-te{color:#4338ca!important;font-weight:700}.rep-crit-yes{color:#dc2626!important;font-weight:700}.rep-crit-no{color:#64748b!important;font-weight:600}
.rep-summary-box{background:#eef2ff;border:1px solid #5fc782;border-radius:14px;padding:20px 22px}
.rep-summary-box h3{margin:0 0 10px;font-size:16px;font-weight:800;color:#2ea145;padding:0}
.rep-summary-box p{margin:0;font-size:14px;line-height:1.7;color:#1e8a59}
.flash{padding:12px 16px;border-radius:12px;margin-bottom:16px;font-size:12.5px;font-weight:500;border:1px solid transparent}
.flash.success{background:var(--ok-l);color:#12805a;border-color:#c5ead9}.flash.error{background:var(--danger-l);color:#b8343a;border-color:#f7cfd1}
.foot{text-align:center;color:#9aa8b5;font-size:10.5px;padding:20px 0 6px}
/* widget */
div[data-testid="stForm"] label p,div[data-testid="stWidgetLabel"] p{font-size:11.5px;font-weight:700;color:var(--ink2)}
.stButton>button,.stDownloadButton>button,div[data-testid="stFormSubmitButton"]>button{border-radius:11px;font-weight:600;font-size:12.5px;border:0;padding:.55rem 1.1rem;background:var(--brand-l);color:var(--brand-d)}
.stButton>button:hover,.stDownloadButton>button:hover,div[data-testid="stFormSubmitButton"]>button:hover{background:#c9ede8;color:var(--brand-d)}
.stButton>button[kind="primary"],div[data-testid="stFormSubmitButton"]>button[kind="primaryFormSubmit"],.stDownloadButton>button[kind="primary"]{background:var(--brand);color:#fff;box-shadow:0 4px 12px rgba(13,148,136,.28)}
.stButton>button[kind="primary"]:hover,div[data-testid="stFormSubmitButton"]>button[kind="primaryFormSubmit"]:hover{background:var(--brand-d);color:#fff}
div[data-baseweb="input"],div[data-baseweb="select"]>div,div[data-baseweb="textarea"]{border-radius:10px}
@media(max-width:1050px){.stats-grid{grid-template-columns:repeat(2,1fr)}.pert-stats{grid-template-columns:repeat(2,1fr)}.rep-cards{grid-template-columns:1fr}}
@media(max-width:700px){.block-container{padding:1rem .8rem!important}.welcome-mark{font-size:60px}.pert-stats{grid-template-columns:1fr}.pert-main{padding:17px}}
@media print{section[data-testid="stSidebar"],header,.stButton,.stDownloadButton,iframe[title*="print"]{display:none!important}.block-container{padding:0!important;max-width:none}}

/* ===== Menu sidebar (tombol besar) ===== */
section[data-testid="stSidebar"]{width:300px!important;min-width:300px!important}
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"]{min-height:0;height:auto;padding:.9rem 1rem 0}
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding:.4rem 1.1rem 1.5rem}
section[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:.4rem}
.brand{padding:0 6px 22px;gap:14px}
.brand-icon{width:50px;height:50px;border-radius:15px}.brand-icon svg{width:26px;height:26px}
.brand b{font-size:18px;letter-spacing:1.8px}.brand small{font-size:11.5px}
.nav-label{font-size:11px;padding:0 10px 12px}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button{width:100%!important;height:58px;min-height:58px;justify-content:flex-start!important;gap:0;padding:0 14px!important;border-radius:15px!important;background:transparent!important;border:0!important;box-shadow:none!important;color:#b7c9d9!important;transition:background .15s,transform .15s}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button::before{content:"";flex:none;width:40px;height:40px;margin-right:16px;border-radius:12px;background-color:rgba(255,255,255,.07);background-repeat:no-repeat;background-position:center;background-size:21px}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button>div,section[data-testid="stSidebar"] [class*="st-key-nav_"] button [data-testid="stMarkdownContainer"]{width:auto;justify-content:flex-start;text-align:left}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button p{font-size:16.5px!important;font-weight:600!important;color:inherit!important;margin:0;letter-spacing:.1px}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button:hover{background:rgba(255,255,255,.08)!important;color:#fff!important;transform:translateX(3px)}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="primary"],section[data-testid="stSidebar"] [class*="st-key-nav_"] button[data-testid="stBaseButton-primary"]{background:linear-gradient(90deg,rgba(20,184,166,.38),rgba(20,184,166,.08))!important;color:#fff!important;box-shadow:inset 4px 0 0 #2dd4bf!important}
section[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="primary"]::before,section[data-testid="stSidebar"] [class*="st-key-nav_"] button[data-testid="stBaseButton-primary"]::before{background-color:var(--brand);box-shadow:0 6px 16px rgba(13,148,136,.55)}
.sidebar-bottom{margin-top:26px;padding:16px}
.mini-house{width:44px;height:44px}
.sidebar-bottom b{font-size:14.5px}
section[data-testid="stSidebar"]::-webkit-scrollbar{width:0}
/* ===== Polesan tampilan ===== */
.stApp{background:radial-gradient(1200px 500px at 85% -10%,#dff3f0 0%,transparent 60%),var(--bg)}
.topbar{border-left:5px solid var(--brand);box-shadow:var(--shadow);background:#fff}
.eyebrow::before{content:"";display:inline-block;width:18px;height:3px;border-radius:3px;background:var(--brand);vertical-align:middle;margin-right:8px}
.page-head h1{font-size:32px}
.panel,.stat-card,.pert-main,.rep-card{transition:box-shadow .2s,transform .2s}
.stat-card:hover,.rep-card:hover{transform:translateY(-3px);box-shadow:0 10px 28px rgba(15,31,46,.10)}
.panel:hover{box-shadow:0 10px 28px rgba(15,31,46,.08)}
table.rp th{background:linear-gradient(180deg,#f3f8f8,#eaf2f3);color:var(--brand-d);border-bottom:2px solid #d5e6e5}
table.rp tbody tr:nth-child(even){background:#fafcfc}
table.rp tbody tr:hover{background:#eef8f6}
table.rp tr.critical-row{background:#fff6f6}
table.rp td{padding:14px 12px}
.pill,.pert-pill{letter-spacing:.2px}
.welcome{box-shadow:0 14px 34px rgba(15,76,74,.28)}
.stButton>button,.stDownloadButton>button,div[data-testid="stFormSubmitButton"]>button{min-height:44px;transition:all .15s}
.stButton>button:hover,.stDownloadButton>button:hover{transform:translateY(-1px)}
div[data-testid="stTextInput"] input,div[data-testid="stNumberInput"] input,textarea{border-radius:10px}
.foot{border-top:1px dashed #d5dee5;margin-top:24px}

/* ===== Ukuran judul (menimpa gaya h1-h3 bawaan Streamlit) ===== */
.pert-main h1.pert-title{display:flex!important;align-items:center;gap:12px;font-size:22px!important;line-height:1.3!important;font-weight:800!important;letter-spacing:-.2px;margin:0 0 10px!important;padding:0!important;color:var(--ink)}
.pert-main h1.pert-title svg{width:26px!important;height:26px!important;flex:none;color:var(--brand)}
.pert-main h1.pert-title span{font-size:22px!important}
.pert-subtitle{font-size:13px!important;line-height:1.9}
.pert-probability h3{font-size:17px!important;line-height:1.35!important;margin:0 0 16px!important}
.page-head h1{font-size:30px!important;line-height:1.25!important;padding:0!important}
.welcome h2{font-size:22px!important;line-height:1.3!important}
.panel h3{font-size:15px!important;line-height:1.4!important}
.rep-summary-box h3{font-size:16px!important}
@media(max-width:700px){.pert-main h1.pert-title,.pert-main h1.pert-title span{font-size:18px!important}.page-head h1{font-size:24px!important}}
""" + nav_icon_css()
