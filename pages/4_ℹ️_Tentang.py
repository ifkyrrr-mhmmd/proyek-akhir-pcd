import streamlit as st

st.set_page_config(page_title="Tentang Aplikasi", page_icon="ℹ️", layout="wide")

st.title("ℹ️ Tentang Aplikasi & Metodologi")

# --- SECTION: ABOUT APP ---
st.markdown("""
**Digital Archive Enhancer** adalah aplikasi web yang dibangun murni menggunakan **Python (Streamlit & NumPy)**. 
Tujuan utamanya adalah melakukan restorasi dan perbaikan kualitas citra dari dokumen lama atau hasil pindai (scan) yang kusam, pudar, atau memiliki banyak bercak noda.
""")

st.write("---")

# --- SECTION: METODOLOGI ---
st.subheader("📚 Metodologi Pengolahan Citra Digital")
st.write("Aplikasi ini menggunakan pipeline pemrosesan citra dengan urutan sebagai berikut:")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### 1. Contrast Stretching")
        st.markdown("""
        **Tujuan:** Memperbaiki rentang dinamis piksel gambar.
        
        Seringkali dokumen lama terlihat pudar karena pikselnya terpusat di tengah-tengah histogram (keabu-abuan). 
        Contrast stretching akan meregangkan nilai piksel ini agar yang paling gelap menjadi benar-benar hitam (0), dan yang paling terang menjadi benar-benar putih (255).
        
        **Rumus:**
        $$ P_{new} = \\frac{P_{old} - Min}{Max - Min} \\times 255 $$
        """)

with col2:
    with st.container(border=True):
        st.markdown("### 2. Median Filter")
        st.markdown("""
        **Tujuan:** Menghilangkan noise salt-and-pepper (bercak/titik noda).
        
        Konvolusi menggunakan filter rata-rata (mean filter) biasanya membuat tepi tulisan menjadi kabur (blur). 
        Median filter mengatasi ini dengan cara mengurutkan nilai piksel tetangga dan mengambil nilai tengahnya (median), sehingga noda hilang namun tepi teks tetap tajam.
        """)

with col3:
    with st.container(border=True):
        st.markdown("### 3. Thresholding (Otsu)")
        st.markdown("""
        **Tujuan:** Binerisasi gambar (mengubah jadi hitam dan putih mutlak).
        
        Algoritma **Otsu** digunakan untuk secara otomatis mencari nilai ambang batas (threshold) optimal yang memisahkan antara objek (teks) dan latar belakang (kertas) dengan cara memaksimalkan varians antar kelas (between-class variance).
        """)

st.write("---")

# --- SECTION: TIM DEVELOPER ---
st.subheader("👨‍💻 Tim Pengembang")

# Buat card anggota
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div style='background-color:#1A1F2E; padding: 20px; border-radius: 10px; text-align: center; border: 1px solid #4A90D9;'>
        <h1 style='margin:0;'>🧑‍💻</h1>
        <h3 style='margin:10px 0;'>Anggota 1</h3>
        <p style='color:#A0AEC0;'>Image Processing Logic</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div style='background-color:#1A1F2E; padding: 20px; border-radius: 10px; text-align: center; border: 1px solid #4A90D9;'>
        <h1 style='margin:0;'>🧑‍💻</h1>
        <h3 style='margin:10px 0;'>Anggota 2</h3>
        <p style='color:#A0AEC0;'>Streamlit UI & Frontend</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div style='background-color:#1A1F2E; padding: 20px; border-radius: 10px; text-align: center; border: 1px solid #4A90D9;'>
        <h1 style='margin:0;'>🧑‍💻</h1>
        <h3 style='margin:10px 0;'>Anggota 3</h3>
        <p style='color:#A0AEC0;'>Testing & Integrasi</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.caption("Projek Akhir Mata Kuliah Pengolahan Citra Digital")
