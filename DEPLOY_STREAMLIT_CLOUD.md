# Deploy ke Streamlit Community Cloud

1. Ekstrak ZIP, lalu upload **isi folder** `rumahplan_streamlit` ke repository GitHub
   (`app.py`, `core.py`, `requirements.txt`, folder `.streamlit` harus berada di root repository).
   Pastikan folder `.streamlit` ikut ter-upload (folder berawalan titik kadang tersembunyi).
2. Buka https://share.streamlit.io dan login dengan akun GitHub.
3. Klik **Create app** → pilih repository dan branch.
4. **Main file path**: `app.py`
5. Klik **Deploy**. Alamat aplikasi: `https://nama-app.streamlit.app`.

## Catatan database
Data disimpan di SQLite (`proyek_rumah.db`) pada penyimpanan sementara Streamlit Cloud.
Perubahan dari website bisa kembali ke data awal saat aplikasi di-reboot atau di-deploy ulang,
dan data yang sama terlihat oleh semua pengunjung. Gunakan database eksternal bila butuh penyimpanan permanen.

## Cetak PDF
Menu Laporan → tombol **Cetak / Simpan PDF** membuka dialog cetak browser; pilih "Simpan sebagai PDF".
