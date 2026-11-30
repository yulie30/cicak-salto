#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 2: Manajemen Dataset BPS (TPT Kelompok Umur, Kemiskinan P0, Gini Ratio)
"""

import streamlit as st
import pandas as pd

st.title("📊 Eksplorasi Dataset Statistik BPS")
st.caption("Pengelolaan data terintegrasi: Tingkat Pengangguran Terbuka (TPT), Persentase Penduduk Miskin (P0), dan Gini Ratio.")

@st.cache_data
def get_default_datasets():
    df_tpt = pd.read_csv("bps_tpt_kelompok_umur.csv", sep=None, engine="python")
    df_p0 = pd.read_csv("bps_kemiskinan_p0_provinsi.csv", sep=None, engine="python")
    df_gini = pd.read_csv("bps_gini_ratio_provinsi.csv", sep=None, engine="python")
    return df_tpt, df_p0, df_gini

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