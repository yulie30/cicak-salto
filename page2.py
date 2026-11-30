#! /usr/bin/env python3
# -- coding: utf-8 --
"""
Halaman 1: Beranda & Ringkasan Indikator Utama BPS
"""

import os
import streamlit as st

st.markdown("""
<div class="hero-box">
    <h1>📊 Dashboard Analisis Kesejahteraan & Ketenagakerjaan Indonesia</h1>
    <p>Eksplorasi Big Data Statistik Badan Pusat Statistik (BPS): Tingkat Pengangguran Terbuka (TPT), Persentase Penduduk Miskin (P0), dan Gini Ratio.</p>
</div>
""", unsafe_allow_html=True)

if os.path.exists("WELCOME_BIGDATA.png"):
    st.image("WELCOME_BIGDATA.png", use_container_width=True)

st.subheader("📌 Ringkasan Indikator Makro Sosial-Ekonomi Nasional (BPS)")
st.caption("Snapshot kondisi indikator utama berdasarkan publikasi resmi Badan Pusat Statistik Indonesia.")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(
        label="👷 Tingkat Pengangguran Terbuka (TPT)",
        value="4,91%",
        delta="-0,41% (YoY Membaik)",
        delta_color="normal"
    )
    st.caption("Dominasi tertinggi pada kelompok umur muda (15–24 tahun).")

with col2:
    st.metric(
        label="📉 Persentase Penduduk Miskin (P0)",
        value="8,57%",
        delta="-0,46% (Menurun)",
        delta_color="normal"
    )
    st.caption("Perbandingan ketimpangan kemiskinan wilayah Perkotaan vs Perdesaan.")

with col3:
    st.metric(
        label="⚖️ Rasio Gini (Ketimpangan)",
        value="0,381",
        delta="-0,007 (Lebih Merata)",
        delta_color="normal"
    )
    st.caption("Mengukur tingkat ketimpangan pengeluaran penduduk (0 = merata sempurna).")

st.markdown("---")

st.subheader("🗂️ Ruang Lingkup Dataset Kelompok")
c1, c2, c3 = st.columns(3)

with c1:
    with st.container(border=True):
        st.markdown("#### 1. TPT Kelompok Umur")
        st.write(
            "Mengukur persentase angkatan kerja yang belum terserap pasar kerja berdasarkan "
            "kelompok usia produktif (15–19 tahun hingga 60+ tahun) untuk memetakan pengangguran usia muda."
        )
        st.link_button("🔗 Buka Tabel BPS", "https://share.google/puX8QiMLyhEuFklPZ", use_container_width=True)

with c2:
    with st.container(border=True):
        st.markdown("#### 2. Kemiskinan (P0) Provinsi")
        st.write(
            "Mengukur Headcount Index (P0), yaitu persentase penduduk yang berada di bawah "
            "Garis Kemiskinan (GK) menurut Provinsi serta klasifikasi Perkotaan dan Perdesaan."
        )
        st.link_button("🔗 Buka Tabel BPS", "https://share.google/6b5xEEExY7RtAR128", use_container_width=True)

with c3:
    with st.container(border=True):
        st.markdown("#### 3. Gini Ratio Provinsi")
        st.write(
            "Mengukur derajat ketidakmerataan distribusi pengeluaran penduduk di seluruh provinsi "
            "Indonesia pada wilayah Perkotaan, Perdesaan, serta gabungan Perkotaan+Perdesaan."
        )
        st.link_button("🔗 Buka Tabel BPS", "https://share.google/EoSrBpaAoIe0aZyTS", use_container_width=True)

st.info("💡 *Petunjuk Navigasi:* Gunakan menu di sebelah kiri untuk melihat tabel data mentah & mengunggah CSV/Excel BPS (*Dataset Statistik BPS), mengeksplorasi grafik interaktif (Visualisasi & Analisis), atau melihat anggota tim (Profil Kelompok*).")