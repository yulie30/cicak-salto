import os
import streamlit as st
import pandas as pd

st.title("📊 Eksplorasi Dataset Statistik BPS")
st.caption("Pengelolaan data terintegrasi: Tingkat Pengangguran Terbuka (TPT), Persentase Penduduk Miskin (P0), dan Gini Ratio.")

# Fungsi dataset bawaan sesuai struktur 3 tabel resmi BPS agar langsung jalan tanpa error
@st.cache_data
def get_default_datasets():
    # 1. Data TPT Berdasarkan Kelompok Umur (%) - BPS
    df_tpt = pd.DataFrame({
        "Kelompok_Umur": [
            "15-19", "20-24", "25-29", "30-34", "35-39",
            "40-44", "45-49", "50-54", "55-59", "60+"
        ],
        "2022_Agustus": [29.08, 17.02, 7.13, 3.84, 2.61, 2.15, 2.04, 1.98, 1.85, 1.42],
        "2023_Agustus": [28.91, 16.82, 6.89, 3.52, 2.40, 1.96, 1.84, 1.76, 1.65, 1.28],
        "2024_Agustus": [27.32, 15.34, 6.45, 3.28, 2.18, 1.81, 1.70, 1.62, 1.51, 1.15]
    })

    # 2. Data Persentase Penduduk Miskin (P0) Menurut Provinsi dan Daerah (%) - BPS
    df_p0 = pd.DataFrame({
        "Provinsi": [
            "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Jambi",
            "Sumatera Selatan", "Bengkulu", "Lampung", "DKI Jakarta", "Jawa Barat",
            "Jawa Tengah", "DI Yogyakarta", "Jawa Timur", "Banten", "Bali",
            "Nusa Tenggara Barat", "Nusa Tenggara Timur", "Kalimantan Barat",
            "Sulawesi Selatan", "Papua"
        ],
        "Perkotaan_2024": [9.45, 7.62, 4.68, 5.71, 8.85, 9.88, 13.12, 7.89, 4.30, 6.95, 9.21, 10.15, 7.12, 5.42, 3.55, 13.45, 8.75, 4.52, 4.85, 5.12],
        "Perdesaan_2024": [16.82, 8.45, 7.15, 7.42, 6.48, 12.15, 14.05, 12.40, 0.00, 9.85, 11.95, 12.30, 13.45, 7.18, 5.10, 12.35, 23.15, 7.48, 10.65, 34.80],
        "Total_2024": [14.23, 7.99, 5.97, 6.67, 7.10, 10.97, 13.56, 10.69, 4.30, 7.46, 10.47, 10.83, 9.79, 5.84, 4.00, 12.91, 19.48, 6.32, 8.06, 26.03]
    })

    # 3. Data Gini Ratio Menurut Provinsi dan Daerah - BPS
    df_gini = pd.DataFrame({
        "Provinsi": [
            "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Jambi",
            "Sumatera Selatan", "Bengkulu", "Lampung", "DKI Jakarta", "Jawa Barat",
            "Jawa Tengah", "DI Yogyakarta", "Jawa Timur", "Banten", "Bali",
            "Nusa Tenggara Barat", "Nusa Tenggara Timur", "Kalimantan Barat",
            "Sulawesi Selatan", "Papua"
        ],
        "Perkotaan_2024": [0.328, 0.326, 0.312, 0.335, 0.348, 0.354, 0.365, 0.334, 0.423, 0.428, 0.391, 0.445, 0.388, 0.368, 0.369, 0.382, 0.324, 0.338, 0.395, 0.315],
        "Perdesaan_2024": [0.271, 0.258, 0.254, 0.281, 0.289, 0.298, 0.295, 0.286, 0.000, 0.318, 0.315, 0.342, 0.312, 0.294, 0.311, 0.329, 0.298, 0.284, 0.338, 0.412],
        "Total_2024": [0.294, 0.297, 0.287, 0.306, 0.315, 0.331, 0.328, 0.303, 0.423, 0.412, 0.364, 0.435, 0.365, 0.359, 0.356, 0.361, 0.316, 0.311, 0.377, 0.396]
    })

    return df_tpt, df_p0, df_gini

df_tpt, df_p0, df_gini = get_default_datasets()

# Fitur Opsional: Upload file CSV/Excel resmi BPS dari komputer
with st.expander("📤 Unggah File CSV / Excel Hasil Unduhan Langsung dari BPS (Opsional)"):
    uploaded_file = st.file_uploader(
        "Pilih file (.csv atau .xlsx) dari BPS untuk mengganti salah satu tabel pratinjau di bawah:",
        type=["csv", "xlsx"]
    )
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith(".csv"):
                df_custom = pd.read_csv(uploaded_file)
            else:
                df_custom = pd.read_excel(uploaded_file)
            st.success(f"Berhasil memuat file: **{uploaded_file.name}** ({df_custom.shape[0]} baris, {df_custom.shape[1]} kolom)")
            st.dataframe(df_custom, use_container_width=True)
        except Exception as e:
            st.error(f"Gagal membaca file: {e}")

# Tabulasi 3 Dataset Utama Kelompok
tab1, tab2, tab3 = st.tabs([
    "1️⃣ TPT Kelompok Umur",
    "2️⃣ Penduduk Miskin (P0) Provinsi",
    "3️⃣ Gini Ratio Provinsi"
])

with tab1:
    st.subheader("Tabel Tingkat Pengangguran Terbuka (TPT) Menurut Kelompok Umur (%)")
    col_a, col_b = st.columns([3, 1])
    with col_a:
        st.dataframe(df_tpt, use_container_width=True, hide_index=True)
    with col_b:
        st.markdown("**Statistik Ringkas (2024):**")
        st.metric("Tertinggi (15-19 Thn)", f"{df_tpt['2024_Agustus'].max():.2f}%")
        st.metric("Terendah (60+ Thn)", f"{df_tpt['2024_Agustus'].min():.2f}%")
        st.download_button(
            "⬇️ Unduh CSV TPT",
            df_tpt.to_csv(index=False).encode("utf-8"),
            "bps_tpt_kelompok_umur.csv",
            "text/csv",
            use_container_width=True
        )

with tab2:
    st.subheader("Tabel Persentase Penduduk Miskin (P0) Menurut Provinsi & Daerah (%)")
    prov_filter_p0 = st.multiselect(
        "Filter Provinsi (Kosongkan untuk menampilkan semua):",
        options=df_p0["Provinsi"].tolist(),
        key="filter_p0"
    )
    df_p0_view = df_p0[df_p0["Provinsi"].isin(prov_filter_p0)] if prov_filter_p0 else df_p0
    st.dataframe(df_p0_view, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Unduh CSV Kemiskinan (P0)",
        df_p0_view.to_csv(index=False).encode("utf-8"),
        "bps_kemiskinan_p0_provinsi.csv",
        "text/csv"
    )

with tab3:
    st.subheader("Tabel Gini Ratio Menurut Provinsi & Daerah")
    prov_filter_gini = st.multiselect(
        "Filter Provinsi (Kosongkan untuk menampilkan semua):",
        options=df_gini["Provinsi"].tolist(),
        key="filter_gini"
    )
    df_gini_view = df_gini[df_gini["Provinsi"].isin(prov_filter_gini)] if prov_filter_gini else df_gini
    st.dataframe(df_gini_view, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Unduh CSV Gini Ratio",
        df_gini_view.to_csv(index=False).encode("utf-8"),
        "bps_gini_ratio_provinsi.csv",
        "text/csv"
    )
