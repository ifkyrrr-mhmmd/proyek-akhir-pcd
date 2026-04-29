import streamlit as st
import matplotlib.pyplot as plt
from PIL import Image
import io
import numpy as np

st.set_page_config(page_title="Hasil Pemrosesan", page_icon="📊", layout="wide")

st.title("📊 Hasil Pemrosesan Dokumen")

results = st.session_state.get('processed_images', None)
filename = st.session_state.get('filename', 'document')

if results is None:
    st.warning("Belum ada dokumen yang diproses. Silakan upload dan proses dokumen terlebih dahulu.")
    if st.button("Kembali ke Halaman Upload"):
        st.switch_page("pages/2_📤_Upload.py")
    st.stop()

# Fungsi helper untuk plot histogram
def plot_histogram(image_array, title):
    fig, ax = plt.subplots(figsize=(6, 3))
    # Jika RGB, jadikan 1D untuk kemudahan atau grayscale dulu
    if len(image_array.shape) == 3:
        # Luma standard
        gray = np.dot(image_array[..., :3], [0.299, 0.587, 0.114]).flatten()
    else:
        gray = image_array.flatten()
        
    # Styling plot agar cocok dengan tema dark
    fig.patch.set_facecolor('#1A1F2E')
    ax.set_facecolor('#1A1F2E')
    ax.tick_params(colors='white')
    ax.spines['bottom'].set_color('white')
    ax.spines['top'].set_color('none')
    ax.spines['right'].set_color('none')
    ax.spines['left'].set_color('white')
    
    ax.hist(gray, bins=256, range=[0, 256], color='#4A90D9', alpha=0.8)
    ax.set_title(title, color='white')
    return fig

# --- SECTION 1: PERBANDINGAN UTAMA (BEFORE/AFTER) ---
st.subheader("👁️ Perbandingan Sebelum & Sesudah")

col1, col2 = st.columns(2)
with col1:
    st.markdown("### 🔴 ORIGINAL (Kusam/Pudar)")
    st.image(results['original'], use_container_width=True)
    st.pyplot(plot_histogram(results['original'], "Histogram Asli"))

with col2:
    st.markdown("### 🟢 FINAL (Bersih & Tajam)")
    st.image(results['final'], use_container_width=True)
    st.pyplot(plot_histogram(results['final'], "Histogram Final (Biner)"))

st.write("---")

# --- SECTION 2: PREVIEW TIAP TAHAP (STEP-BY-STEP) ---
st.subheader("🔬 Detail Tiap Tahapan Pemrosesan")
st.write("Berikut adalah hasil citra dari setiap algoritma yang dijalankan secara berurutan dalam pipeline:")

step1, step2, step3 = st.columns(3)

with step1:
    with st.expander("Tahap 1: Contrast Stretching", expanded=True):
        st.image(results['contrast_stretched'], use_container_width=True)
        st.caption("Piksel dinormalkan ke rentang penuh (0-255). Kontras meningkat.")

with step2:
    with st.expander("Tahap 2: Median Filter", expanded=True):
        st.image(results['median_filtered'], use_container_width=True)
        st.caption("Noise bercak hilang tanpa membuat teks menjadi blur (kabur).")

with step3:
    with st.expander(f"Tahap 3: Thresholding (Nilai: {results.get('threshold_value', '?')})", expanded=True):
        st.image(results['final'], use_container_width=True)
        st.caption("Binerisasi menjadi hitam dan putih pekat.")

st.write("---")

# --- SECTION 3: DOWNLOAD & ACTION ---
st.subheader("💾 Simpan Hasil")

# Convert array final ke PIL Image agar bisa disimpan
final_img_pil = Image.fromarray(results['final'])
buf = io.BytesIO()
final_img_pil.save(buf, format="PNG")
byte_im = buf.getvalue()

col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])

with col_btn1:
    st.download_button(
        label="⬇️ Download Hasil (PNG)",
        data=byte_im,
        file_name=f"enhanced_{filename.split('.')[0]}.png",
        mime="image/png",
        type="primary",
        use_container_width=True
    )

with col_btn2:
    if st.button("🔄 Proses Gambar Lain", use_container_width=True):
        st.switch_page("pages/2_📤_Upload.py")
