import streamlit as st

st.set_page_config(page_title="Pilih Kategori", page_icon="📂", layout="wide")

st.title("📂 Pilih Kategori Dokumen")
st.write("Silakan pilih jenis dokumen yang ingin Anda proses. Pengkategorian ini membantu dalam mengorganisasi jenis arsip Anda.")

# Define kategori
kategori_list = {
    "Modul Perkuliahan": {
        "icon": "📚",
        "desc": "Modul, buku cetak, atau handout materi perkuliahan lawas yang mulai memudar."
    },
    "Catatan Tulisan Tangan": {
        "icon": "📝",
        "desc": "Buku catatan, coretan tangan, atau ringkasan kuliah yang tintanya mulai hilang."
    },
    "Surat / Dokumen Resmi": {
        "icon": "✉️",
        "desc": "Arsip surat resmi, sertifikat, atau dokumen ketik lama yang kertasnya sudah menguning/kusam."
    }
}

# CSS untuk kartu kategori
st.markdown("""
    <style>
    div[data-testid="stRadio"] > div {
        background-color: #1A1F2E;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid rgba(74, 144, 217, 0.3);
    }
    div[data-testid="stRadio"] label {
        font-size: 1.2rem !important;
        font-weight: 600;
        cursor: pointer;
    }
    </style>
""", unsafe_allow_html=True)

# Pilihan Kategori
selected = st.radio(
    "Kategori Tersedia:",
    list(kategori_list.keys()),
    index=0
)

st.write("---")

# Tampilkan deskripsi kategori yang dipilih
col1, col2 = st.columns([1, 4])
with col1:
    st.markdown(f"<h1 style='text-align: center; font-size: 4rem;'>{kategori_list[selected]['icon']}</h1>", unsafe_allow_html=True)
with col2:
    st.subheader(f"Kategori: {selected}")
    st.write(kategori_list[selected]['desc'])
    
    if st.button("Lanjut ke Upload ➡️", type="primary"):
        # Simpan ke session state
        st.session_state['selected_category'] = selected
        st.switch_page("pages/2_📤_Upload.py")
