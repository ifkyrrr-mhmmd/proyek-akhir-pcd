import streamlit as st
import numpy as np
from PIL import Image
import sys
import os

# Tambahkan path root ke sys.path agar bisa import package processing
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from processing import pipeline

st.set_page_config(page_title="Upload & Proses", page_icon="📤", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .param-box {
        background-color: #1A1F2E;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #4A90D9;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📤 Upload Dokumen Asli")

# Cek kategori
kategori = st.session_state.get('selected_category', 'Belum dipilih')
st.info(f"Kategori Dokumen Saat Ini: **{kategori}**")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Pilih File Gambar")
    uploaded_file = st.file_uploader(
        "Format didukung: JPG, PNG, BMP", 
        type=['jpg', 'jpeg', 'png', 'bmp']
    )
    
    if uploaded_file is not None:
        try:
            # Baca gambar pakai Pillow lalu konversi ke NumPy array
            image = Image.open(uploaded_file)
            # Pastikan format gambar didukung (RGB/Grayscale)
            if image.mode not in ('L', 'RGB'):
                image = image.convert('RGB')
            img_array = np.array(image)
            
            st.success("File berhasil diunggah!")
            
            # Preview gambar dalam expander agar tidak menghabiskan tempat
            with st.expander("Preview Dokumen Asli", expanded=True):
                st.image(image, use_container_width=True, caption="Dokumen Original")
                
        except Exception as e:
            st.error(f"Gagal membaca file gambar: {e}")
            img_array = None
    else:
        img_array = None

with col2:
    st.markdown('<div class="param-box">', unsafe_allow_html=True)
    st.subheader("⚙️ Pengaturan Parameter")
    
    # 1. Median Filter Parameter
    st.markdown("**1. Median Filter**")
    median_kernel = st.select_slider(
        "Ukuran Kernel (N×N):",
        options=[3, 5, 7],
        value=3,
        help="Kernel lebih besar menghilangkan noise lebih tebal tapi berisiko membuat teks blur."
    )
    
    st.write("---")
    
    # 2. Thresholding Parameter
    st.markdown("**2. Thresholding (Binerisasi)**")
    thresh_method = st.radio(
        "Metode Threshold:",
        options=["Otsu (Otomatis)", "Manual"],
        index=0,
        help="Otsu secara otomatis mencari nilai batas (threshold) terbaik berdasarkan histogram warna."
    )
    
    manual_th = 128
    if thresh_method == "Manual":
        manual_th = st.slider("Nilai Threshold Manual:", min_value=0, max_value=255, value=128)
        
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tombol Eksekusi
    if img_array is not None:
        st.write("")
        if st.button("🚀 PROSES DOKUMEN", type="primary", use_container_width=True):
            
            # Persiapkan parameter
            params = {
                'median_kernel': median_kernel,
                'thresh_method': 'otsu' if thresh_method == "Otsu (Otomatis)" else 'manual',
                'manual_thresh': manual_th
            }
            
            # Proses dengan progress spinner
            with st.spinner('Menjalankan pipeline pemrosesan citra...'):
                results = pipeline.process_image(img_array, params)
                
                # Simpan ke session state
                st.session_state['processed_images'] = results
                st.session_state['filename'] = uploaded_file.name
                
            st.success("Pemrosesan selesai!")
            st.switch_page("pages/3_📊_Hasil.py")
    else:
        st.button("🚀 PROSES DOKUMEN", type="primary", disabled=True, use_container_width=True)
        st.caption("Silakan unggah gambar terlebih dahulu.")
