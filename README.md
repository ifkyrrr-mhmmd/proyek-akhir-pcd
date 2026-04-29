# 📄 Digital Archive Enhancer

Aplikasi web berbasis Python (Streamlit) untuk melakukan restorasi dan perbaikan kualitas citra dari dokumen lama atau hasil pindai (scan) yang kusam, pudar, atau memiliki noda.

Proyek ini dibuat untuk memenuhi Tugas Akhir Mata Kuliah Pengolahan Citra Digital.

## ✨ Fitur & Metodologi

Aplikasi ini menggunakan 3 metode Pengolahan Citra Digital murni dengan operasi matriks NumPy:
1. **Contrast Stretching** - Memperbaiki dokumen pudar dengan menormalkan rentang histogram ke 0-255.
2. **Median Filter** - Menghilangkan noise salt-and-pepper (bercak noda) menggunakan ukuran kernel yang dapat diatur (3x3, 5x5, 7x7) tanpa menyebabkan teks menjadi kabur.
3. **Thresholding (Otsu/Manual)** - Mengubah citra menjadi biner (hitam-putih mutlak) untuk memperjelas teks. Metode Otsu otomatis mencari nilai ambang batas terbaik.

## 🚀 Cara Instalasi & Menjalankan

Aplikasi ini dibangun 100% menggunakan Python murni tanpa bergantung pada framework Frontend (HTML/CSS/JS) eksternal berkat [Streamlit](https://streamlit.io/).

### Persyaratan
- Python 3.10 atau lebih baru

### Langkah-langkah
1. **Clone repository ini**
   ```bash
   git clone https://github.com/ifkyrrr-mhmmd/proyek-akhir-pcd.git
   cd proyek-akhir-pcd
   ```

2. **Buat Virtual Environment (Sangat disarankan)**
   ```bash
   python -m venv .venv
   
   # Aktivasi (Windows)
   .\.venv\Scripts\activate
   
   # Aktivasi (Mac/Linux)
   source .venv/bin/activate
   ```

3. **Install Dependensi**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Aplikasi**
   ```bash
   streamlit run app.py
   ```
   Aplikasi akan otomatis terbuka di browser pada alamat `http://localhost:8501`.

## 📁 Struktur Direktori
- `app.py` - Halaman utama aplikasi Streamlit
- `pages/` - Halaman lain (Kategori, Upload, Hasil, Tentang)
- `processing/` - Modul algoritma pengolahan citra murni (NumPy)
- `.streamlit/` - Konfigurasi tema UI

---
*Dibuat oleh Tim Pengembang untuk Projek Akhir PCD.*
