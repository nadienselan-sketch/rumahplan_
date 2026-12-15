# RUMAHPLAN — Streamlit

Sistem Manajemen Proyek Pembangunan Rumah (UAS Teknik Pemodelan & Simulasi), dikonversi dari Flask ke **Streamlit** untuk Streamlit Community Cloud.

## 9 menu
Dashboard · Manajemen Proyek · Data Aktivitas · Jaringan Proyek · Analisis CPM · Analisis PERT · Gantt Chart · Simulasi · Laporan

## Fitur
- CPM (ES, EF, LS, LF, slack, jalur kritis) dan PERT (TE, varians, σ, Z-score, probabilitas target)
- Jaringan AON lingkaran (ES/EF/LS/LF) untuk CPM dan PERT
- 4 Gantt chart (CPM & PERT, jadwal awal ES–EF dan akhir LS–LF)
- Simulasi keterlambatan (kritis, non-kritis dalam slack, non-kritis melebihi slack) dengan Gantt sebelum/sesudah
- Tambah/hapus aktivitas, ekspor CSV, cetak/simpan PDF dari browser
- Rumus perhitungan identik dengan versi Flask (modul `core.py` diambil dari `app.py` asli)

## Menjalankan lokal
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Struktur
- `app.py` — antarmuka Streamlit (9 menu)
- `core.py` — logika CPM/PERT/jaringan/simulasi + database SQLite
- `gantt_html.py` — pembuat Gantt chart
- `style_css.py` — tema warna & gaya RUMAHPLAN
- `proyek_rumah.db` — database awal (15 aktivitas contoh)
- `.streamlit/config.toml` — tema dan konfigurasi server
