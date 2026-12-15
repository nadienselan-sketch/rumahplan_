"""RUMAHPLAN — Sistem Manajemen Proyek Pembangunan Rumah (versi Streamlit).
Aplikasi UAS Teknik Pemodelan & Simulasi: CPM, PERT, jaringan AON, Gantt, simulasi, laporan."""
from datetime import date
from html import escape

import streamlit as st

import core
import gantt_html as gx
from core import bulat, fmt
from style_css import CSS

st.set_page_config(page_title='RUMAHPLAN · Manajemen Proyek Rumah', page_icon='🏠', layout='wide',
                   initial_sidebar_state='expanded')
st.markdown(f'<style>{CSS}</style>', unsafe_allow_html=True)

MENUS = ['Dashboard', 'Manajemen Proyek', 'Data Aktivitas', 'Jaringan Proyek', 'Analisis CPM',
         'Analisis PERT', 'Gantt Chart', 'Simulasi', 'Laporan']
HOUSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/></svg>'

if 'menu' not in st.session_state:
    st.session_state['menu'] = MENUS[0]
if 'show_quick_nav' not in st.session_state:
    st.session_state['show_quick_nav'] = False

def goto(menu):
    st.session_state['menu'] = menu
    st.session_state['show_quick_nav'] = False

def toggle_quick_nav():
    st.session_state['show_quick_nav'] = not st.session_state['show_quick_nav']


def html_frame(html, height, scrolling=True):
    """Tampilkan HTML mandiri di iframe (st.iframe bila tersedia, fallback ke components untuk Streamlit lama)."""
    if hasattr(st, 'iframe'):
        st.iframe(html, height=int(height))
    else:
        import streamlit.components.v1 as components
        components.html(html, height=int(height), scrolling=scrolling)

def flash(kind, msg):
    st.session_state.setdefault('_flash', []).append((kind, msg))

def show_flash():
    for kind, msg in st.session_state.pop('_flash', []):
        st.markdown(f'<div class="flash {kind}">{escape(msg)}</div>', unsafe_allow_html=True)

def H(s):
    st.markdown(s.replace('\n', ''), unsafe_allow_html=True)

def page_head(eyebrow, title, desc):
    H(f'<div class="page-head"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1><p>{desc}</p></div>')

def pill(critical, cls='pill'):
    return f'<span class="{cls} {"critical" if critical else "normal"}">{"Kritis" if critical else "Nonkritis"}</span>'

def table(headers, rows, row_cls=None, extra=''):
    th = ''.join(f'<th>{h}</th>' for h in headers)
    body = ''.join(f'<tr class="{(row_cls[i] if row_cls else "")}">' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>'
                   for i, r in enumerate(rows))
    return f'<div class="table-wrap"><table class="rp {extra}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

def path_line(paths, label=None):
    lab = f'<b style="margin-right:8px">{label}</b>' if label else ''
    inner = '<br>'.join(''.join(f'<span>{c}</span>' + ('<b>→</b>' if i < len(p) - 1 else '') for i, c in enumerate(p)) for p in paths)
    return f'<div class="path-line">{lab}{inner}</div>'

# ------------------------------------------------------------------ data
project = core.get_project()
acts = core.get_activities()

# ------------------------------------------------------------------ sidebar
with st.sidebar:
    H(f'<div class="brand"><span class="brand-icon">{HOUSE}</span><span><b>RUMAHPLAN</b><small>Project Management</small></span></div><div class="nav-label">MENU UTAMA</div>')
    for _i, _m in enumerate(MENUS):
        st.button(_m, key=f'nav_{_i}', on_click=goto, args=(_m,), use_container_width=True,
                  type='primary' if st.session_state['menu'] == _m else 'secondary')
    H(f'<div class="sidebar-bottom"><div class="mini-house">{HOUSE}</div><b>Proyek Rumah</b><small>Studi kasus UAS</small></div>')

menu = st.session_state['menu']
H(f'<div class="topbar"><div><span class="eyebrow">SISTEM MANAJEMEN PROYEK</span><div class="top-title">{escape(project["name"])}</div></div><div class="user-chip"><span class="avatar">A</span><span>Administrator</span></div></div>')

# Tombol cadangan untuk membuka daftar fitur berurutan ke bawah
nav_btn_col, _ = st.columns([2.2, 7.8])
with nav_btn_col:
    st.button('☰ Pilih Fitur / Menu', key='toggle_quick_nav_btn', on_click=toggle_quick_nav)

if st.session_state['show_quick_nav']:
    with st.container(border=True):
        st.caption('Pilih menu fitur:')
        for idx, m_name in enumerate(MENUS):
            st.button(
                m_name,
                key=f'qnav_{idx}',
                on_click=goto,
                args=(m_name,),
                use_container_width=True,
                type='primary' if menu == m_name else 'secondary',
            )

show_flash()

# ================================================================== helpers perhitungan
def pert_pack():
    return core.pert_analysis(acts, project['target_days'])

def net_panel(title, desc, svg, result, dur_label):
    head = (f'<div class="panel" style="margin-bottom:0;border-bottom-left-radius:0;border-bottom-right-radius:0;border-bottom:0">'
            f'<div class="panel-head"><div><h3>{title}</h3><p>{desc}</p></div><span class="pill critical">Merah = Jalur Kritis</span></div></div>')
    H(head)
    if not result['rows']:
        H(f'<div class="panel"><p class="muted">{escape(result.get("error") or "Belum ada aktivitas.")}</p></div>'); return
    css = ('body{margin:0;font-family:"Plus Jakarta Sans","Segoe UI",sans-serif}.net-scroll{overflow:auto;border-radius:14px;background:#3f4346;padding:24px;min-height:460px}'
           '.net-svg{display:block;max-width:none}.aon-edge{fill:none;stroke:#e8edf3;stroke-width:2.6;opacity:.95}.aon-edge.critical{stroke:#e5484d;stroke-width:3.5}'
           '.aon-qval{font-size:13px;font-weight:800;fill:#243244;text-anchor:middle;dominant-baseline:central}'
           '.aon-center-code{font-size:13px;font-weight:900;fill:#172334;text-anchor:middle;dominant-baseline:central}.aon-center-code.milestone{font-size:11px}'
           '.aon-center-dur{font-size:11px;font-weight:800;fill:#172334;text-anchor:middle;dominant-baseline:central}.aon-slack{font-size:12px;font-weight:700;fill:#edf2f7;text-anchor:middle}')
    svg_s = str(svg)
    import re
    hgt = int(re.search(r'height="(\d+)"', svg_s).group(1)) + 70
    html_frame(f'<style>{css}</style><div class="net-scroll">{svg_s}</div>', min(hgt, 900))
    legend = (f'<div class="panel" style="border-top-left-radius:0;border-top-right-radius:0;border-top:0;margin-top:-1rem">'
              f'<div class="muted"><b>Kode</b> (atas) &amp; <b>{dur_label}</b> (bawah) · <b>ES/EF</b> = mulai/selesai paling awal (kiri-atas / kanan-atas, biru &amp; kuning) · '
              f'<b>LS/LF</b> = mulai/selesai paling lambat (kiri-bawah / kanan-bawah, merah muda &amp; hijau) · <b>Slack = LS − ES</b>.</div>'
              f'{path_line(result["paths"], "Jalur kritis:")}<p class="muted">Durasi proyek: <b>{fmt(result["duration"])} hari</b>.</p></div>')
    H(legend)

def gantt_panel(title, desc, result):
    H(f'<div class="panel" style="margin-bottom:6px"><h3>{title}</h3><p class="muted">{desc}</p></div>')
    html, h = gx.page(result['rows'], gx.CHARTS_AWAL_AKHIR, gx.LEGEND_AA)
    html_frame(html, h)

# ================================================================== 1. DASHBOARD
if menu == 'Dashboard':
    page_head('OVERVIEW', 'Dashboard', 'Ringkasan kondisi dan perencanaan proyek pembangunan rumah.')
    cpm = core.safe_analyze(acts)
    pert, pacts, variance, sd, z, prob = pert_pack()
    c1, c2 = st.columns([8, 4], gap='medium')
    with c1:
        H(f'<div class="welcome"><div><span class="welcome-tag">PROYEK AKTIF</span><h2>{escape(project["name"])}</h2>'
          f'<p>{escape(project["description"] or "Belum ada deskripsi proyek.")}</p>'
          f'<div class="welcome-meta">Mulai: {escape(project["start_date"] or "Belum ditentukan")} <i>•</i> Target: {project["target_days"]} hari</div></div><div class="welcome-mark">⌂</div></div>')
        st.button('＋ Kelola Aktivitas', type='primary', on_click=goto, args=('Data Aktivitas',))
    with c2:
        H(f'<div class="panel"><div class="panel-head"><div><h3>Ringkasan PERT</h3><p>Perkiraan peluang selesai sesuai target.</p></div></div>'
          f'<div class="prob-number">{prob*100:.1f}<small>%</small></div><div class="progress"><span style="width:{min(prob*100,100)}%"></span></div>'
          f'<p class="muted" style="margin-top:10px">Nilai probabilitas dihitung dari expected duration dan standar deviasi jalur kritis PERT.</p></div>')
    H(f'<div class="stats-grid">'
      f'<div class="stat-card"><div class="stat-icon blue">☷</div><span>Total Aktivitas</span><strong>{len(acts)}</strong><small>pekerjaan terdaftar</small></div>'
      f'<div class="stat-card purple"><div class="stat-icon">◷</div><span>Durasi CPM</span><strong>{cpm["duration"]} <em>hari</em></strong><small>berdasarkan durasi tetap</small></div>'
      f'<div class="stat-card orange"><div class="stat-icon">◆</div><span>Aktivitas Kritis</span><strong>{len(cpm["critical"])}</strong><small>slack sama dengan nol</small></div>'
      f'<div class="stat-card green"><div class="stat-icon">∿</div><span>Probabilitas PERT</span><strong>{prob*100:.1f}<em>%</em></strong><small>target {project["target_days"]} hari</small></div></div>')
    c3, c4 = st.columns([8, 4], gap='medium')
    with c3:
        rows = [[f'<b>{r["code"]}</b>', escape(r['name']), escape(r['predecessors'] or '-'), f'{bulat(r["duration"])} hari', pill(r['critical'])] for r in cpm['rows'][:7]]
        H('<div class="panel"><div class="panel-head"><div><h3>Aktivitas Proyek</h3><p>Daftar ringkas pekerjaan pembangunan rumah.</p></div></div>'
          + table(['Kode', 'Nama Aktivitas', 'Predecessor', 'Durasi', 'Status CPM'], rows) + '</div>')
    with c4:
        pl = path_line(cpm['paths']) if cpm['paths'] else '<p class="muted">Belum dapat ditentukan.</p>'
        H(f'<div class="panel"><div class="panel-head"><div><h3>Jalur Kritis</h3><p>Rangkaian aktivitas yang menentukan durasi proyek.</p></div></div>{pl}'
          f'<div class="note">Aktivitas kritis: {", ".join(cpm["critical"])}</div></div>')
        st.button('Lihat analisis →', on_click=goto, args=('Analisis CPM',))

# ================================================================== 2. MANAJEMEN PROYEK
elif menu == 'Manajemen Proyek':
    page_head('PENGATURAN', 'Manajemen Proyek', 'Atur informasi dasar proyek pembangunan rumah.')
    try:
        sd_val = date.fromisoformat(project['start_date']) if project['start_date'] else date.today()
    except ValueError:
        sd_val = date.today()
    with st.form('form_project'):
        a, b = st.columns(2)
        name = a.text_input('Nama Proyek', value=project['name'])
        start = b.date_input('Tanggal Mulai', value=sd_val)
        desc = st.text_area('Deskripsi Proyek', value=project['description'] or '', height=100)
        a, b = st.columns(2)
        target = a.number_input('Target Penyelesaian (angka)', min_value=1, step=1, value=int(project['target_days']))
        units = ['hari', 'minggu']
        unit = b.selectbox('Satuan Waktu', units, index=units.index(project['unit']) if project['unit'] in units else 0, format_func=str.capitalize)
        if st.form_submit_button('Simpan Perubahan', type='primary'):
            if not name.strip():
                st.error('Nama proyek wajib diisi dan target hari harus berupa angka positif.')
            else:
                core.update_project(name.strip(), desc.strip(), start.isoformat(), int(target), unit)
                flash('success', 'Informasi proyek berhasil disimpan.'); st.rerun()

# ================================================================== 3. DATA AKTIVITAS
elif menu == 'Data Aktivitas':
    page_head('INPUT DATA', 'Data Aktivitas', 'Kelola pekerjaan, predecessor, durasi CPM, dan estimasi PERT.')
    H('<div class="panel" style="margin-bottom:0;border-bottom-left-radius:0;border-bottom-right-radius:0"><div class="panel-head" style="margin:0"><div><h3>Tambah Aktivitas</h3><p>Isi estimasi PERT dengan urutan a ≤ m ≤ b.</p></div></div></div>')
    with st.form('form_act', clear_on_submit=False):
        c = st.columns([1, 3, 2, 1.3])
        code = c[0].text_input('Kode', placeholder='Contoh: P', max_chars=8)
        name = c[1].text_input('Nama Aktivitas', placeholder='Nama pekerjaan')
        pred = c[2].text_input('Predecessor', placeholder='Contoh: A,B atau -')
        dur = c[3].number_input('Durasi CPM', min_value=1, step=1, value=1)
        c = st.columns(4)
        a_ = c[0].number_input('Optimistis (a)', min_value=1, step=1, value=1)
        m_ = c[1].number_input('Paling mungkin (m)', min_value=1, step=1, value=1)
        b_ = c[2].number_input('Pesimistis (b)', min_value=1, step=1, value=1)
        c[3].markdown('<div style="height:1.7rem"></div>', unsafe_allow_html=True)
        if c[3].form_submit_button('＋ Tambah', type='primary'):
            try:
                core.add_activity(code, name, pred, dur, a_, m_, b_)
                flash('success', 'Aktivitas berhasil ditambahkan.'); st.rerun()
            except Exception as e:
                st.error(str(e))

    H('<div style="height:18px"></div>')
    rows = [[f'<b>{a["code"]}</b>', escape(a['name']), escape(a['predecessors'] or '-'), bulat(a['duration']), bulat(a['a']), bulat(a['m']), bulat(a['b'])] for a in acts]
    H(f'<div class="panel"><div class="panel-head"><div><h3>Daftar Aktivitas ({len(acts)})</h3><p>Data yang tersimpan pada database proyek.</p></div></div>'
      + table(['Kode', 'Nama Aktivitas', 'Predecessor', 'Durasi CPM', 'a', 'm', 'b'], rows) + '</div>')
    if acts:
        d1, d2, d3 = st.columns([3, 1, 2])
        pick = d1.selectbox('Hapus aktivitas', [a['id'] for a in acts], format_func=lambda i: next(f'{a["code"]} — {a["name"]}' for a in acts if a['id'] == i))
        d2.markdown('<div style="height:1.7rem"></div>', unsafe_allow_html=True)
        if d2.button('Hapus'):
            core.delete_activity(pick)
            flash('success', 'Aktivitas dihapus. Periksa kembali ketergantungan aktivitas berikutnya.'); st.rerun()
    with st.expander('Kembalikan data contoh (15 aktivitas)'):
        ok = st.checkbox('Saya yakin ingin mengganti semua aktivitas dengan data contoh')
        if st.button('Kembalikan data contoh', disabled=not ok):
            core.reset_activities(); flash('success', 'Data contoh 15 aktivitas berhasil dikembalikan.'); st.rerun()

# ================================================================== 4. JARINGAN PROYEK
elif menu == 'Jaringan Proyek':
    page_head('VISUALISASI KETERGANTUNGAN', 'Jaringan Proyek', 'Diagram AON (Activity on Node) untuk metode CPM dan PERT, lengkap dengan ES, EF, LS, LF, slack, dan jalur kritis.')
    nets = core.network_context(acts)
    net_panel('Jaringan Proyek CPM', 'Memakai durasi CPM pada data aktivitas.', nets['cpm_svg'], nets['cpm'], 'Durasi')
    net_panel('Jaringan Proyek PERT', 'Memakai expected time TE = (a + 4m + b) / 6 sebagai durasi.', nets['pert_svg'], nets['pert_res'], 'TE')

# ================================================================== 5. ANALISIS CPM
elif menu == 'Analisis CPM':
    page_head('ANALISIS JADWAL', 'Analisis CPM', 'Perhitungan maju, perhitungan mundur, slack, dan jalur kritis.')
    try:
        res = core.analyze(acts)
    except Exception as e:
        st.error(str(e)); st.stop()
    H(f'<div class="stats-grid compact"><div class="stat-card"><span>Durasi Proyek</span><strong>{res["duration"]} <em>hari</em></strong></div>'
      f'<div class="stat-card"><span>Aktivitas Kritis</span><strong>{len(res["critical"])}</strong></div>'
      f'<div class="stat-card"><span>Total Aktivitas</span><strong>{len(res["rows"])}</strong></div></div>')
    rows = [[f'<b>{r["code"]}</b>', escape(r['name']), bulat(r['duration']), r['es'], r['ef'], r['ls'], r['lf'], r['slack'], pill(r['critical'])] for r in res['rows']]
    H('<div class="panel"><div class="panel-head"><div><h3>Hasil Perhitungan CPM</h3><p>ES = waktu mulai paling awal; EF = waktu selesai paling awal; LS dan LF = waktu mulai dan selesai paling lambat.</p></div></div>'
      + table(['Kode', 'Aktivitas', 'Durasi', 'ES', 'EF', 'LS', 'LF', 'Slack', 'Status'], rows, ['critical-row' if r['critical'] else '' for r in res['rows']]) + '</div>')
    st.download_button('↓ Ekspor CSV', core.export_csv_text().encode('utf-8'), file_name='laporan_proyek_rumah.csv', mime='text/csv')
    H(f'<div class="panel" style="margin-top:18px"><h3>Jalur Kritis</h3>{path_line(res["paths"])}<p class="muted">Aktivitas dengan slack 0 adalah aktivitas kritis. Keterlambatan pada aktivitas kritis dapat menunda penyelesaian proyek.</p></div>')
    H('<div class="panel"><p class="muted">Gantt chart hasil CPM (jadwal awal dan akhir) ada di menu <b>Gantt Chart</b>.</p></div>')

# ================================================================== 6. ANALISIS PERT
elif menu == 'Analisis PERT':
    result, pacts, var, sd, z, prob = pert_pack()
    wave = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17c3 0 3-10 6-10s3 10 6 10 3-6 6-6"/><path d="M3 20h18"/></svg>'
    crit = set(result.get('critical', []))
    rows1 = [[f'<b>{a["code"]}</b>', escape(a['name']), f'{a["a"]:.0f}', f'{a["m"]:.0f}', f'{a["b"]:.0f}', f'<span class="te">{a["te"]:.2f}</span>',
              f'{a["variance"]:.4f}', f'{a["sd"]:.2f}',
              '<span class="pert-pill pert-critical">Kritis</span>' if a['code'] in crit else '<span class="pert-pill pert-normal">Non-kritis</span>'] for a in pacts]
    rows2 = [[f'<b>{r["code"]}</b>', escape(r['name']), fmt(r['duration']), fmt(r['es']), fmt(r['ef']), fmt(r['ls']), fmt(r['lf']), fmt(r['slack']),
              '<span class="pert-pill pert-critical">Kritis</span>' if r['critical'] else '<span class="pert-pill pert-normal">Non-kritis</span>'] for r in result['rows']]
    t1 = table(['ID', 'AKTIVITAS', 'A<br>(OPTIMIS)', 'M<br>(MODUS)', 'B<br>(PESIMIS)', 'EXPECTED<br>TIME (TE)', 'VARIANS<br>(σ²)', 'STD<br>DEVIASI (σ)', 'JALUR<br>KRITIS PERT'],
               rows1, ['critical-row' if a['code'] in crit else '' for a in pacts], 'center')
    t2 = table(['ID', 'AKTIVITAS', 'DURASI<br>(TE)', 'ES', 'EF', 'LS', 'LF', 'SLACK', 'STATUS'], rows2, ['critical-row' if r['critical'] else '' for r in result['rows']], 'center')
    H(f'<div class="pert-main"><h1 class="pert-title">{wave}<span>Analisis Ketidakpastian &amp; Probabilitas PERT</span></h1>'
      f'<div class="pert-subtitle">Formulasi: <span class="pert-formula">TE = (a + 4m + b) / 6</span> &nbsp;|&nbsp; Varians: <span class="pert-formula">σ² = ((b - a) / 6)²</span> &nbsp;|&nbsp; Std Deviasi: <span class="pert-formula">σ = (b - a) / 6</span></div>'
      f'<div style="margin-top:24px">{t1}</div>'
      f'<section class="pert-probability" style="margin-top:25px"><h3>Perhitungan Jadwal PERT (durasi = TE)</h3>{t2}'
      f'{path_line(result["paths"], "Jalur kritis PERT:")}<p class="pert-note">Jaringan proyek PERT ada di menu Jaringan Proyek, dan Gantt chart PERT ada di menu Gantt Chart.</p></section>'
      f'<section class="pert-probability"><h3>Kalkulasi Probabilitas Normal Z-Score Proyek</h3><div class="pert-stats">'
      f'<div class="pert-stat"><span>Expected Duration (TEp)</span><strong>{result["duration"]:.3f} <small>Hari</small></strong></div>'
      f'<div class="pert-stat"><span>Varians Proyek (σ²p)</span><strong>{var:.4f}</strong></div>'
      f'<div class="pert-stat"><span>Std Deviasi Proyek (σp)</span><strong>{sd:.2f}</strong></div>'
      f'<div class="pert-stat"><span>Target Waktu (T)</span><strong style="color:var(--brand-d)">{project["target_days"]:.0f} Hari</strong></div></div>'
      f'<div class="pert-result"><div><div class="pert-result-label">RUMUS Z = (T - TEp) / σp</div><div class="pert-z">Z = ({project["target_days"]:.0f} - {result["duration"]:.2f}) / {sd:.2f} = {z:.3f}</div></div>'
      f'<div><div class="pert-result-label">PROBABILITAS SELESAI TEPAT WAKTU</div><div class="pert-percent">{prob*100:.1f}%</div></div></div></section>'
      f'<p class="pert-note">Catatan: Probabilitas PERT merupakan pendekatan dengan asumsi distribusi normal total durasi proyek. Varians proyek dijumlahkan pada jalur kritis berdasarkan expected time. '
      f'Angka pada halaman ini ditampilkan tanpa angka di belakang koma; perhitungan internal tetap menggunakan nilai desimal agar hasil analisis tetap dihitung dari data aslinya.</p></div>')

# ================================================================== 7. GANTT CHART
elif menu == 'Gantt Chart':
    page_head('VISUALISASI JADWAL', 'Gantt Chart', 'Empat Gantt chart dari hasil perhitungan: CPM dan PERT, masing-masing untuk jadwal paling awal (ES–EF) dan paling lambat (LS–LF).')
    cpm = core.safe_analyze(acts); pres = core.safe_analyze(core.pert_acts(acts), 'te')
    if cpm['rows']:
        gantt_panel('Gantt Chart CPM', f'Kiri: jadwal paling awal (ES–EF). Kanan: jadwal paling lambat (LS–LF). Durasi proyek {fmt(cpm["duration"])} hari.', cpm)
        gantt_panel('Gantt Chart PERT', f'Kiri: jadwal paling awal (ES–EF). Kanan: jadwal paling lambat (LS–LF) dengan durasi TE. Durasi proyek {fmt(pres["duration"])} hari.', pres)
    else:
        H(f'<div class="panel"><p class="muted">{escape(cpm.get("error") or "Belum ada aktivitas.")}</p></div>')

# ================================================================== 8. SIMULASI
elif menu == 'Simulasi':
    page_head('UJI SKENARIO', 'Simulasi Keterlambatan', 'Mulai aktivitas diundur (misalnya seharusnya mulai di hari ke-3, karena terlambat baru mulai di hari ke-4). Durasi aktivitas tetap; yang berubah hanya waktu mulainya.')
    LABEL = {'kritis': 'Aktivitas kritis terlambat', 'dalam_slack': 'Non-kritis terlambat DALAM slack time', 'lewat_slack': 'Non-kritis terlambat MELEBIHI slack time'}
    TEXTS = {'kritis': 'Aktivitas pada jalur kritis diundur. Tidak ada slack, jadi waktu selesai proyek ikut mundur.',
             'dalam_slack': 'Aktivitas non-kritis diundur sebesar atau di bawah slack time-nya. Waktu selesai proyek tidak berubah.',
             'lewat_slack': 'Aktivitas non-kritis diundur melebihi slack time-nya. Kelebihannya mendorong waktu selesai proyek.'}
    if not acts:
        H('<div class="panel"><p class="muted">Belum ada aktivitas.</p></div>'); st.stop()
    codes = [a['code'] for a in acts]
    names = {a['code']: a['name'] for a in acts}
    sp = st.session_state.setdefault('sim', {'method': 'cpm', 'code': None, 'delay': 2, 'run': False})
    def run_preset(code, delay):
        st.session_state['sim'].update({'code': code, 'delay': delay, 'run': True})
    H('<div class="panel" style="margin-bottom:0;border-bottom-left-radius:0;border-bottom-right-radius:0"><h3>Atur Skenario Keterlambatan</h3><p class="muted" style="margin:0">Pilih metode, aktivitas yang terlambat, dan berapa hari mulainya diundur dari jadwal paling awal (ES).</p></div>')
    with st.form('form_sim'):
        c = st.columns([1, 2.2, 1.2, 1])
        method = c[0].radio('Metode', ['CPM', 'PERT'], index=0 if sp['method'] == 'cpm' else 1, horizontal=True).lower()
        idx = codes.index(sp['code']) if sp['code'] in codes else 0
        code = c[1].selectbox('Aktivitas yang terlambat', codes, index=idx, format_func=lambda x: f'{x} — {names[x]}')
        delay = c[2].number_input('Mulai diundur (hari)', min_value=1, step=1, value=int(sp['delay']))
        c[3].markdown('<div style="height:1.7rem"></div>', unsafe_allow_html=True)
        go = c[3].form_submit_button('Jalankan Simulasi', type='primary')
    if go:
        sp.update({'method': method, 'code': code, 'delay': int(delay), 'run': True})
    method = sp['method']
    key = 'duration' if method == 'cpm' else 'te'
    work = acts if method == 'cpm' else core.pert_acts(acts)
    H(f'<div class="panel" style="margin-top:18px;margin-bottom:8px"><h3>Tiga skenario yang diuji</h3><p class="muted" style="margin:0">Klik untuk menjalankan contoh otomatis dengan metode yang sedang dipilih ({method.upper()}).</p></div>')
    presets = core.pick_presets(work, key)
    cols = st.columns(3) if presets else []
    for i, (col, p) in enumerate(zip(cols, presets), 1):
        with col:
            H(f'<div class="scen"><b>0{i} · {LABEL[p["kind"]]}</b><p>{TEXTS[p["kind"]]}</p><p><b>Contoh:</b> aktivitas {p["code"]} diundur {p["delay"]} hari.</p></div>')
            st.button('Jalankan contoh', key=f'pre{i}', on_click=run_preset, args=(p['code'], p['delay']))
    if sp['run'] and sp['code'] in codes:
        try:
            sim = core.delay_simulation(work, key, sp['code'], sp['delay'])
        except ValueError as e:
            st.error(str(e)); st.stop()
        sel, dl = sp['code'], sp['delay']
        H(f'<div class="sim-verdict {"bad" if sim["changed"] else "ok"}"><strong>{LABEL[sim["kind"]]}: waktu selesai proyek {"BERUBAH" if sim["changed"] else "TIDAK berubah"}</strong>{escape(sim["why"])}</div>')
        H(f'<div class="stats-grid"><div class="stat-card"><span>Waktu Selesai Awal</span><strong>{fmt(sim["old"])} <em>hari</em></strong></div>'
          f'<div class="stat-card"><span>Waktu Selesai Setelah Terlambat</span><strong>{fmt(sim["new"])} <em>hari</em></strong></div>'
          f'<div class="stat-card"><span>Perubahan</span><strong>{"+" if sim["delta"] > 0 else ""}{fmt(sim["delta"])} <em>hari</em></strong></div>'
          f'<div class="stat-card"><span>Slack {sel} (awal)</span><strong>{fmt(sim["slack"])} <em>hari</em></strong></div></div>')
        imp = ', '.join(sim['impacted']) if sim['impacted'] else 'tidak ada'
        rows = [[f'<b>{r["code"]}</b>', escape(r['name']), fmt(r['es']), fmt(r['ef']), fmt(r['nes']), fmt(r['nef']), fmt(r['shift']), fmt(r['slack']), fmt(r['nslack']), pill(r['ncritical'])] for r in sim['rows']]
        H(f'<div class="panel"><h3>Perbandingan Jadwal dan Jalur Kritis</h3><p><b>Jalur kritis sebelum:</b> {", ".join(sim["old_critical"])}</p><p><b>Jalur kritis sesudah:</b> {", ".join(sim["new_critical"])}</p>'
          f'<p><b>Aktivitas penerus yang ikut bergeser:</b> {imp}</p>'
          + table(['Kode', 'Aktivitas', 'ES awal', 'EF awal', 'ES baru', 'EF baru', 'Geser', 'Slack awal', 'Slack baru', 'Status baru'], rows,
                  ['critical-row' if r['code'] == sel else '' for r in sim['rows']]) + '</div>')
        H(f'<div class="panel" style="margin-bottom:6px"><h3>Gantt Chart Simulasi ({method.upper()})</h3><p class="muted">Kiri: jadwal awal (ES–EF). Kanan: jadwal setelah aktivitas {sel} terlambat {dl} hari. Bar oranye bergaris = aktivitas yang terlambat.</p></div>')
        charts = [{'title': 'Jadwal Awal', 's': 'es', 'e': 'ef', 'cls': 'awal', 'crit': 'critical'},
                  {'title': 'Setelah Terlambat', 's': 'nes', 'e': 'nef', 'cls': 'sim', 'crit': 'ncritical', 'delayed': sel}]
        html, h = gx.page(sim['rows'], charts, gx.LEGEND_SIM)
        html_frame(html, h)

# ================================================================== 9. LAPORAN
elif menu == 'Laporan':
    page_head('DOKUMENTASI', 'Laporan &amp; Ekspor', f'Ringkasan lengkap hasil analisis CPM &amp; PERT proyek {escape(project["name"])}.')
    cpm = core.safe_analyze(acts)
    pert, pacts, var, sd, z, prob = pert_pack()
    by = {p['code']: p for p in pacts}
    b1, b2, _ = st.columns([1.3, 1.7, 5])
    b1.download_button('↓ Unduh CSV', core.export_csv_text().encode('utf-8'), file_name='laporan_proyek_rumah.csv', mime='text/csv', use_container_width=True)
    with b2:
        html_frame('<style>html,body{margin:0;padding:0;overflow:hidden;background:transparent}button{width:100%;height:44px;background:#0d9488;color:#fff;border:0;border-radius:11px;font:600 14px "Segoe UI",sans-serif;cursor:pointer;white-space:nowrap;box-shadow:0 4px 12px rgba(13,148,136,.28)}button:hover{background:#0f766e}</style><button onclick="window.parent.print()">🖨 Cetak / Simpan PDF</button>', 46)
    rows = []
    for r in cpm['rows']:
        pa = by.get(r['code'])
        te = f'{pa["te"]:.2f}'.rstrip('0').rstrip('.') if pa else r['duration']
        rows.append([f'<b>{r["code"]}</b>', escape(r['name']), escape(r['predecessors'] or '-'),
                     f'{bulat(r["a"])}-{bulat(r["m"])}-{bulat(r["b"])}', f'<span class="rep-te">{te}</span>', f'<b>{r["duration"]}</b>',
                     r['es'], r['ef'], r['ls'], r['lf'], r['slack'],
                     '<span class="rep-crit-yes">Ya</span>' if r['critical'] else '<span class="rep-crit-no">Tidak</span>'])
    crit_txt = ' → '.join(cpm['critical'])
    H(f'<div class="panel report-sheet"><div class="rep-cards"><div class="rep-card"><span>Durasi CPM:</span><strong class="c-indigo">{cpm["duration"]} Hari</strong></div>'
      f'<div class="rep-card"><span>Jalur Kritis:</span><strong class="c-red">{crit_txt}</strong></div>'
      f'<div class="rep-card"><span>Probabilitas PERT:</span><strong class="c-green">{prob*100:.1f}%</strong></div></div>'
      f'<div class="rep-table-box">' + table(['ID', 'Aktivitas', 'Pred', 'a-m-b', 'TE (PERT)', 'CPM (D)', 'ES', 'EF', 'LS', 'LF', 'Slack', 'Kritis'], rows, extra='center') + '</div>'
      f'<div class="rep-summary-box"><h3>Kesimpulan &amp; Rekomendasi Manajemen:</h3><p>Total durasi penyelesaian proyek berdasarkan Critical Path Method (CPM) adalah <strong>{cpm["duration"]} Hari</strong> '
      f'(dengan estimasi waktu harapan PERT sebesar <strong>{pert["duration"]:.2f} Hari</strong>). Jalur kritis yang teridentifikasi adalah <strong>[ {crit_txt} ]</strong>. '
      f'Dengan target waktu <strong>{project["target_days"]} Hari</strong>, probabilitas penyelesaian tepat waktu adalah <strong>{prob*100:.1f}%</strong>. '
      f'Fokuskan pemantauan pada aktivitas kritis untuk mencegah keterlambatan jadwal penyelesaian proyek <strong>{escape(project["name"])}</strong>.</p></div></div>')

H('<div class="foot">RUMAHPLAN · Aplikasi UAS Teknik Pemodelan &amp; Simulasi</div>')