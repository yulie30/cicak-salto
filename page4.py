#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 4: Profil Kelompok & Metodologi Proyek Big Data
"""

import streamlit as st

st.title("👥 Profil Kelompok & Dokumentasi Proyek")
st.caption("Praktikum Big Data (ELA6105) — Analisis Indikator Sosial-Ekonomi Badan Pusat Statistik (BPS)")

st.markdown("---")

st.subheader("🎓 Anggota Tim Pengembang")

# Perbaikan: mendefinisikan 4 kolom (col1, col2, col3, col4)
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(border=True):
        st.markdown("### 🧑‍💻 Anggota 1")
        st.write("**Nama:** Yuliyanti")
        st.write("**NIM:** 021002405012")
        st.write("**Peran:** Tanggung jawab page3")

with col2:
    with st.container(border=True):
        st.markdown("### 📊 Anggota 2")
        st.write("**Nama:** [Muhamad Ari Fahriyansyah]")
        st.write("**NIM:** 021002405013")
        st.write("**Peran:** Tanggung jawab app.py dan page4")

with col3:
    with st.container(border=True):
        st.markdown("### 📈 Anggota 3")
        st.write("**Nama:** [Mohammad Alfa Reza]")
        st.write("**NIM:** 021002405021")
        st.write("**Peran:** Tanggung jawab page2")

with col4:
    with st.container(border=True):
        st.markdown("### 🗂️ Anggota 4")
        st.write("**Nama:** [Diska Yolanda]")
        st.write("**NIM:** [021002405023]")
        st.write("**Peran:** Tanggung jawab page1")

st.markdown("---")

st.subheader("📚 Referensi Sumber Data Badan Pusat Statistik (BPS)")
st.markdown("""
1. **Tingkat Pengangguran Terbuka (TPT) Berdasarkan Kelompok Umur** — Survei Angkatan Kerja Nasional (Sakernas), BPS Indonesia.
2. **Persentase Penduduk Miskin (P0) Menurut Provinsi dan Daerah** — Survei Sosial Ekonomi Nasional (Susenas), BPS Indonesia.
3. **Gini Ratio Menurut Provinsi dan Daerah** — Survei Sosial Ekonomi Nasional (Susenas), BPS Indonesia.
""")

st.success("✅ Aplikasi siap dipresentasikan untuk penilaian Tugas Kelompok Praktikum Big Data.")