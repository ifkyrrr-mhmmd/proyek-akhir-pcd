# 📄 Digital Archive Enhancer — Aplikasi Web Perbaikan Arsip & Dokumen Digital

> **Mata Kuliah:** Pengolahan Citra Digital  
> **Teknologi:** 100% Pure Python (Streamlit + NumPy + Pillow)  
> **Status:** 🟢 Implemented Phase

---

## 1. Deskripsi Proyek

**Digital Archive Enhancer** adalah aplikasi web berbasis Python yang secara otomatis membersihkan dan menajamkan hasil foto/pemindaian arsip atau dokumen lama yang kusam. Aplikasi ini dirancang untuk membantu digitalisasi dokumen seperti modul perkuliahan, catatan tulisan tangan, dan surat-surat penting.

### Masalah yang Diselesaikan

| Masalah | Solusi |
|---------|--------|
| Dokumen lama memiliki kontras rendah (teks pudar) | **Contrast Stretching** menormalkan rentang piksel |
| Bercak noda / noise pada hasil scan | **Median Filter** menghilangkan salt-and-pepper noise |
| Teks tidak tajam, latar belakang kotor | **Thresholding** menghasilkan citra biner hitam-putih pekat |

---

## 2. Metode Pengolahan Citra

### 2.1 Contrast Stretching (Image Enhancement)

```
                    ┌─────────────────────────────┐
  Input Image ──────│  Normalisasi Rentang Piksel  │────── Output
  (kusam/pudar)     │  min → 0,  max → 255        │       (kontras tinggi)
                    └─────────────────────────────┘
```

- **Tujuan:** Mempertegas kontras antara teks yang memudar dan latar belakang kertas yang gelap/kusam
- **Rumus:** `output(x,y) = ((input(x,y) - min) / (max - min)) × 255`
- **Parameter:** Nilai minimum dan maksimum piksel dari citra input

### 2.2 Median Filter (Konvolusi)

```
  ┌───┬───┬───┐
  │ 5 │ 2 │ 8 │     Kernel 3×3
  ├───┼───┼───┤     ──────────►  Nilai tengah (median) = 5
  │ 1 │ 9 │ 3 │     Mengganti piksel pusat
  ├───┼───┼───┤     dengan nilai median
  │ 7 │ 4 │ 6 │     dari tetangganya
  └───┴───┴───┘
```

- **Tujuan:** Menghilangkan bercak noda atau derau (salt-and-pepper noise) tanpa mengaburkan tepi huruf
- **Kernel Size:** 3×3 (default), bisa disesuaikan user (3×3, 5×5, 7×7)
- **Kelebihan:** Menjaga ketajaman edge/tepi dibanding filter rata-rata

### 2.3 Thresholding (Binerisasi / Citra Biner)

```
  Grayscale Image          Threshold (T)           Binary Image
  ┌──────────────┐        ┌──────────┐        ┌──────────────┐
  │ ░░▓▓████░░░░ │  ────► │ if p > T │ ────►  │ ██████████   │
  │ ░░░▓▓███░░░░ │        │  → 255   │        │    ████████  │
  │ ░░░░▓██░░░░░ │        │ else     │        │      ████    │
  │ ░░░░░░░░░░░░ │        │  → 0     │        │              │
  └──────────────┘        └──────────┘        └──────────────┘
```

- **Tujuan:** Mengubah citra menjadi hitam-putih pekat (teks hitam, latar putih)
- **Metode:** Otsu's Thresholding (otomatis menentukan nilai threshold optimal)
- **Hasil:** Tulisan sangat tajam, ukuran file lebih kecil

---

## 3. Alur Bisnis Proses (Business Process Flow)

### 3.1 Flowchart Utama

```mermaid
flowchart TD
    A(["🏠 User Membuka Aplikasi"]) --> B["📂 Halaman Beranda / Kategori Dokumen"]
    B --> C{"Pilih Kategori"}
    C -->|Modul| D1["📚 Halaman Kategori: Modul"]
    C -->|Catatan| D2["📝 Halaman Kategori: Catatan"]
    C -->|Surat| D3["✉️ Halaman Kategori: Surat"]
    
    D1 --> E["📤 Upload Dokumen"]
    D2 --> E
    D3 --> E
    
    E --> F{"Validasi File"}
    F -->|Format tidak valid| G["⚠️ Tampilkan Pesan Error"]
    G --> E
    F -->|File valid| H["🖼️ Preview Dokumen Asli"]
    
    H --> I["⚙️ Pengaturan Parameter Opsional"]
    I --> J["▶️ Klik Tombol Proses"]
    
    J --> K["🔄 Pipeline Pemrosesan Citra"]
    
    K --> K1["1️⃣ Contrast Stretching"]
    K1 --> K2["2️⃣ Median Filter"]
    K2 --> K3["3️⃣ Thresholding"]
    
    K3 --> L["📊 Halaman Hasil Pemrosesan"]
    L --> M{"Puas dengan Hasil?"}
    
    M -->|Ya| N["💾 Download Hasil"]
    M -->|Tidak| O["🔧 Ubah Parameter"]
    O --> I
    
    N --> P{"Proses Lagi?"}
    P -->|Ya| E
    P -->|Tidak| Q(["👋 Selesai"])
```

### 3.2 Pipeline Pemrosesan Citra (Detail)

```mermaid
flowchart LR
    subgraph INPUT
        A["📷 Dokumen Asli\nKusam / Pudar / Bernoda"]
    end
    
    subgraph STEP1["TAHAP 1: Contrast Stretching"]
        B["Konversi ke Grayscale"] --> C["Hitung Min & Max Piksel"]
        C --> D["Normalisasi ke 0-255"]
    end
    
    subgraph STEP2["TAHAP 2: Median Filter"]
        E["Terapkan Kernel NxN"] --> F["Ganti Piksel dengan\nNilai Median Tetangga"]
    end
    
    subgraph STEP3["TAHAP 3: Thresholding"]
        G["Hitung Threshold Optimal\nOtsu Method"] --> H["Binerisasi:\nPiksel → 0 atau 255"]
    end
    
    subgraph OUTPUT
        I["📄 Dokumen Bersih\nHitam-Putih Tajam"]
    end
    
    A --> B
    D --> E
    F --> G
    H --> I
```

---

## 4. Arsitektur Sistem

### 4.1 Diagram Arsitektur

```mermaid
graph TB
    subgraph APP["🐍 Streamlit App - 100% Python"]
        P1["📄 app.py — Entry Point + Navigasi"]
        P2["📄 pages/beranda.py"]
        P3["📄 pages/kategori.py"]
        P4["📄 pages/upload.py"]
        P5["📄 pages/hasil.py"]
        P6["📄 pages/tentang.py"]
    end
    
    subgraph PROCESSING["⚙️ Image Processing Pipeline"]
        IP1["Contrast Stretching Module"]
        IP2["Median Filter Module"]
        IP3["Thresholding Module"]
    end
    
    subgraph WIDGETS["🎛️ Streamlit Built-in Widgets"]
        W1["st.file_uploader — Upload Gambar"]
        W2["st.slider — Atur Parameter"]
        W3["st.image — Tampilkan Gambar"]
        W4["st.columns — Before/After"]
        W5["st.download_button — Download Hasil"]
    end
    
    APP --> WIDGETS
    APP --> PROCESSING
    IP1 --> IP2
    IP2 --> IP3
```

### 4.2 Struktur Folder Proyek

```
projek-akhir/
│
├── app.py                      # Entry point Streamlit + navigasi
├── requirements.txt            # Daftar dependensi
├── issue.md                    # Dokumen ini
├── README.md                   # Dokumentasi proyek
├── .streamlit/
│   └── config.toml             # Konfigurasi tema Streamlit
│
├── pages/                      # Halaman multi-page Streamlit
│   ├── 1_📂_Kategori.py        # Halaman penelusuran kategori
│   ├── 2_📤_Upload.py          # Halaman upload & proses
│   ├── 3_📊_Hasil.py           # Halaman hasil pemrosesan
│   └── 4_ℹ️_Tentang.py         # Halaman tentang aplikasi & tim
│
├── processing/                 # Modul pemrosesan citra
│   ├── __init__.py
│   ├── contrast_stretching.py  # Implementasi Contrast Stretching
│   ├── median_filter.py        # Implementasi Median Filter
│   ├── thresholding.py         # Implementasi Thresholding
│   └── pipeline.py             # Pipeline gabungan ketiga metode
│
└── assets/                     # Asset pendukung
    └── logo.png                # Logo aplikasi
```

> **📌 Keunggulan Streamlit:** Tidak perlu folder `static/`, `templates/`, `uploads/`, atau `results/` terpisah. Semua UI ditulis dalam Python, upload file ditangani oleh `st.file_uploader()`, dan gambar ditampilkan langsung di memori tanpa perlu disimpan ke disk.

---

## 5. Desain Halaman Web (Streamlit Multi-Page)

### 5.1 Peta Halaman (Sitemap)

```mermaid
graph TD
    HOME["🏠 app.py — Beranda\nPenjelasan aplikasi + pilih kategori"]
    
    HOME --> CAT["📂 Kategori\nPilih: Modul / Catatan / Surat"]
    HOME --> UPLOAD["📤 Upload & Proses\nUpload + atur parameter + proses"]
    HOME --> RESULT["📊 Hasil\nPerbandingan before/after + download"]
    HOME --> ABOUT["ℹ️ Tentang\nTentang aplikasi & tim"]
```

### 5.2 Deskripsi Tiap Halaman

| No | Halaman (file) | Deskripsi | Widget Streamlit |
|----|----------------|-----------|------------------|
| 1 | **Beranda** (`app.py`) | Landing page, penjelasan aplikasi, navigasi | `st.title()`, `st.columns()`, `st.page_link()` |
| 2 | **Kategori** (`pages/1_📂_Kategori.py`) | Pilih kategori dokumen (Modul/Catatan/Surat) | `st.selectbox()`, `st.radio()` |
| 3 | **Upload & Proses** (`pages/2_📤_Upload.py`) | Upload dokumen, atur parameter, jalankan proses | `st.file_uploader()`, `st.slider()`, `st.button()` |
| 4 | **Hasil** (`pages/3_📊_Hasil.py`) | Perbandingan before/after, preview tiap tahap | `st.image()`, `st.columns()`, `st.download_button()` |
| 5 | **Tentang** (`pages/4_ℹ️_Tentang.py`) | Info aplikasi, metode, dan tim | `st.markdown()`, `st.expander()` |

---

## 6. Alur Pengguna (User Flow) Detail

### 6.1 Skenario Utama: Upload & Proses Dokumen

```
┌──────────────────────────────────────────────────────────────────────┐
│                        USER FLOW UTAMA                               │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  1. User membuka aplikasi (http://localhost:8501)                     │
│     └─► Melihat halaman Beranda dengan 3 kategori dokumen            │
│                                                                      │
│  2. User memilih kategori (misal: "Modul")                           │
│     └─► Diarahkan ke halaman kategori Modul                          │
│     └─► Melihat riwayat dokumen yang pernah diproses (jika ada)      │
│                                                                      │
│  3. User klik tombol "Upload Dokumen Baru"                           │
│     └─► Muncul area upload (drag & drop / browse file)               │
│     └─► Format yang didukung: JPG, JPEG, PNG, BMP, TIFF             │
│     └─► Maksimal ukuran file: 10 MB                                  │
│                                                                      │
│  4. User memilih file dari komputer                                  │
│     └─► Validasi format dan ukuran file                              │
│     └─► Jika GAGAL → tampilkan pesan error, minta upload ulang       │
│     └─► Jika BERHASIL → tampilkan preview gambar asli                │
│                                                                      │
│  5. User melihat preview dan mengatur parameter (opsional)           │
│     ├─► Median Filter Kernel: 3×3 / 5×5 / 7×7 (default: 3×3)       │
│     ├─► Threshold Method: Otsu (otomatis) / Manual (slider)          │
│     └─► Contrast Stretch: Auto / Custom range                        │
│                                                                      │
│  6. User klik tombol "Proses Dokumen"                                │
│     └─► Loading animation muncul                                     │
│     └─► Backend menjalankan pipeline:                                │
│         ├─► Step 1: Contrast Stretching                              │
│         ├─► Step 2: Median Filter                                    │
│         └─► Step 3: Thresholding                                     │
│                                                                      │
│  7. Hasil ditampilkan di halaman Hasil Pemrosesan                    │
│     ├─► Perbandingan Before / After (side-by-side atau slider)       │
│     ├─► Preview tiap tahap proses (opsional):                        │
│     │   ├─► Hasil Contrast Stretching                                │
│     │   ├─► Hasil Median Filter                                      │
│     │   └─► Hasil Thresholding (final)                               │
│     ├─► Informasi teknis (histogram, ukuran file, dll)               │
│     └─► Tombol "Download Hasil" dan "Proses Ulang"                   │
│                                                                      │
│  8. User download hasil atau kembali untuk proses dokumen lain       │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### 6.2 Skenario Error Handling

| Skenario Error | Response Aplikasi |
|----------------|-------------------|
| File format tidak didukung | Flash message: "Format file tidak didukung. Gunakan JPG, PNG, BMP, atau TIFF" |
| Ukuran file terlalu besar | Flash message: "Ukuran file melebihi batas 10 MB" |
| File corrupt / tidak bisa dibaca | Flash message: "File tidak dapat dibaca. Silakan coba file lain" |
| Proses gagal di server | Flash message: "Terjadi kesalahan saat memproses. Silakan coba lagi" |

---

## 7. Tech Stack & Dependencies

| Komponen | Teknologi | Keterangan |
|----------|-----------|------------|
| **Bahasa** | Python 3.10+ | Satu-satunya bahasa yang digunakan |
| **Web Framework** | Streamlit | Framework web 100% Python, tanpa HTML/CSS/JS |
| **Image Processing** | NumPy | Operasi array/matriks piksel |
| **Image I/O** | Pillow (PIL) | Membaca & menyimpan file gambar |
| **Visualisasi** | Matplotlib | Histogram & grafik analisis citra |

> **📌 Catatan Penting:**  
> - Semua kode ditulis **100% dalam Python** — tidak ada HTML, CSS, atau JavaScript.
> - **NumPy** digunakan untuk implementasi manual algoritma (bukan OpenCV), sesuai tujuan pembelajaran matkul PCD.
> - **Streamlit** menangani seluruh UI: upload file, slider, tampilan gambar, download, dll.

### 7.1 `requirements.txt`

```
streamlit>=1.30.0
numpy>=1.24.0
Pillow>=10.0.0
matplotlib>=3.7.0
```

### 7.2 Cara Menjalankan

```bash
# Install dependencies
pip install -r requirements.txt

# Jalankan aplikasi
streamlit run app.py

# Aplikasi terbuka di browser: http://localhost:8501
```

---

## 8. Timeline Pengerjaan

```mermaid
gantt
    title Timeline Projek Akhir - Digital Archive Enhancer
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b

    section Perencanaan
    Diskusi & Perencanaan           :done, plan, 2026-04-29, 1d
    Finalisasi Desain & Alur        :design, after plan, 2d

    section Image Processing
    Setup Proyek & Struktur Folder  :setup, after design, 1d
    Modul Contrast Stretching       :cs, after setup, 2d
    Modul Median Filter             :mf, after cs, 2d
    Modul Thresholding              :th, after mf, 2d
    Pipeline Gabungan               :pipe, after th, 1d

    section Streamlit UI
    Halaman Beranda & Kategori      :ui1, after setup, 2d
    Halaman Upload & Parameter      :ui2, after ui1, 2d
    Halaman Hasil & Download        :ui3, after ui2, 2d

    section Testing & Finalisasi
    Testing End-to-End              :test, after pipe, 2d
    Bug Fixing & Polish             :fix, after test, 2d
    Dokumentasi & Presentasi        :doc, after fix, 2d
```

---

## 9. Pembagian Tugas (Contoh untuk 3 Anggota)

> **⚠️ Penting:**  
> Pembagian ini bersifat saran. Silakan disesuaikan dengan jumlah dan kemampuan anggota kelompok.

| Anggota | Tanggung Jawab | Detail |
|---------|---------------|--------|
| **Anggota 1** | Image Processing | Implementasi `contrast_stretching.py`, `median_filter.py`, `thresholding.py`, `pipeline.py` |
| **Anggota 2** | Streamlit UI | Semua halaman Streamlit (`app.py`, `pages/`), layout, widget, navigasi |
| **Anggota 3** | Integrasi & Testing | Menghubungkan UI ↔ processing, testing, dokumentasi, README |

Semua anggota: Bug fixing dan persiapan presentasi.

---

## 10. Checklist Pengerjaan

### Persiapan
- [x] Setup Python virtual environment
- [x] Install dependencies (`pip install -r requirements.txt`)
- [x] Buat struktur folder proyek
- [x] Inisialisasi Git repository

### Image Processing (Python + NumPy)
- [x] Implementasi Contrast Stretching (manual dengan NumPy)
- [x] Implementasi Median Filter (manual dengan NumPy)
- [x] Implementasi Thresholding / Otsu (manual dengan NumPy)
- [x] Buat pipeline gabungan ketiga metode
- [x] Unit testing tiap modul processing (Terintegrasi di UI)

### Streamlit UI (100% Python)
- [x] Halaman Beranda (`app.py`) — judul, deskripsi, navigasi
- [x] Halaman Kategori (`pages/1_📂_Kategori.py`) — pilih jenis dokumen
- [x] Halaman Upload (`pages/2_📤_Upload.py`) — upload file, atur parameter, proses
- [x] Halaman Hasil (`pages/3_📊_Hasil.py`) — before/after, preview tiap tahap, download
- [x] Halaman Tentang (`pages/4_ℹ️_Tentang.py`) — info tim & metode
- [x] Konfigurasi tema (`.streamlit/config.toml`)

### Integrasi & Finalisasi
- [x] Hubungkan UI Streamlit ↔ modul processing
- [x] Testing end-to-end dengan dokumen sampel
- [x] Bug fixing & polish
- [x] Penulisan README.md
- [ ] Persiapan presentasi

---

## 11. Log Implementasi (Release v1.0.0)

Berikut adalah daftar pekerjaan yang **telah selesai dieksekusi** pada fase pertama pengembangan ini:

1. **Setup Keamanan & Dependensi**
   - Membuat virtual environment (`.venv`)
   - Membuat file `.gitignore` untuk mencegah kebocoran secret dan file environment ke GitHub.
   - Menginstall `streamlit`, `numpy`, `pillow`, dan `matplotlib` (direkam di `requirements.txt`).

2. **Modul Pengolahan Citra Murni (NumPy)**
   - `processing/contrast_stretching.py`: Logika peregangan kontras untuk menormalkan citra kusam.
   - `processing/median_filter.py`: Pemfilteran noda dioptimasi menggunakan `sliding_window_view` dari NumPy.
   - `processing/thresholding.py`: Implementasi *Otsu Method* manual dengan pencarian *between-class variance* maksimal.
   - `processing/pipeline.py`: Penghubung untuk menjalankan ketiga proses secara berurutan.

3. **Streamlit UI Berdesain Premium**
   - Menulis custom CSS untuk membuat tema aplikasi terlihat modern dan premium.
   - `app.py`: Halaman beranda interaktif.
   - `pages/1_📂_Kategori.py`: Pemilihan jenis dokumen dengan *radio button* kustom.
   - `pages/2_📤_Upload.py`: Halaman unggah foto yang dilengkapi slider untuk *kernel size* dan *thresholding*.
   - `pages/3_📊_Hasil.py`: Penampil hasil _side-by-side_ dan histogram distribusi piksel. Disertai tombol pengunduhan (Download).
   - `pages/4_ℹ️_Tentang.py`: Dokumentasi teori PCD dan profil tim.

4. **Git Repository & Dokumentasi**
   - Menyusun `README.md` interaktif.
   - Melakukan `commit` dan `push` kode secara aman ke repositori Github utama.

---

## 12. Referensi

- **Contrast Stretching:** Gonzalez, R.C. & Woods, R.E. — *Digital Image Processing*, Ch. 3
- **Median Filter:** Gonzalez, R.C. & Woods, R.E. — *Digital Image Processing*, Ch. 5
- **Otsu Thresholding:** Otsu, N. (1979). *A threshold selection method from gray-level histograms*
- **Streamlit Documentation:** https://docs.streamlit.io/
- **NumPy Documentation:** https://numpy.org/doc/

---

> **Catatan:** Dokumen ini bersifat *living document* — akan terus diperbarui seiring progres pengerjaan proyek.
