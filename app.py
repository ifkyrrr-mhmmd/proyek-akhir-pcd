import streamlit as st

# Setup page config (Harus dipanggil paling pertama)
st.set_page_config(
    page_title="Digital Archive Enhancer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Injeksi Custom CSS untuk tampilan premium
st.markdown("""
    <style>
    /* Styling general */
    .stApp {
        background-color: #0E1117;
    }
    
    /* Header hero section */
    .hero {
        text-align: center;
        padding: 3rem 1rem;
        background: linear-gradient(135deg, #1A1F2E 0%, #0E1117 100%);
        border-radius: 20px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.05);
        margin-bottom: 2rem;
    }
    .hero h1 {
        font-size: 3.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #4A90D9, #8C52FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .hero p {
        font-size: 1.2rem;
        color: #A0AEC0;
        max-width: 600px;
        margin: 0 auto;
    }
    
    /* Card Styling */
    div.stCard {
        background-color: #1A1F2E;
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    div.stCard:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.4);
        border-color: #4A90D9;
    }
    </style>
""", unsafe_allow_html=True)

# Inisialisasi session_state
if 'processed_images' not in st.session_state:
    st.session_state['processed_images'] = None
if 'selected_category' not in st.session_state:
    st.session_state['selected_category'] = None

# Hero Section
st.markdown("""
    <div class="hero">
        <h1>Digital Archive Enhancer</h1>
        <p>Restorasi dan tajamkan dokumen lama Anda dengan sentuhan algoritma pemrosesan citra tingkat lanjut.</p>
    </div>
""", unsafe_allow_html=True)

st.write("---")

# Section Penjelasan
st.subheader("🌟 Bagaimana Aplikasi Ini Bekerja?")
st.write("Aplikasi ini menggunakan kombinasi 3 metode Pengolahan Citra Digital (PCD) untuk membersihkan dokumen:")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="stCard">', unsafe_allow_html=True)
    st.markdown("### 1️⃣ Contrast Stretching")
    st.markdown("Mempertegas kontras antara teks yang memudar dan latar belakang kertas kusam dengan menormalkan rentang piksel ke batas maksimum 0-255.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="stCard">', unsafe_allow_html=True)
    st.markdown("### 2️⃣ Median Filter")
    st.markdown("Menghilangkan noda atau derau (*salt-and-pepper noise*) pada hasil pemindaian secara efektif tanpa mengaburkan ketajaman tepi huruf teks.")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="stCard">', unsafe_allow_html=True)
    st.markdown("### 3️⃣ Thresholding (Otsu)")
    st.markdown("Mengubah citra menjadi hitam-putih pekat secara otomatis, memisahkan background (putih) dan teks (hitam) agar dokumen mudah dibaca.")
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")
st.write("")

# Call to Action
st.info("👈 **Silakan mulai dengan memilih kategori di menu navigasi sebelah kiri (Kategori -> Upload).**")
