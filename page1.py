#! /usr/bin/env python3
# -- coding: utf-8 --
"""
Halaman 1: Beranda, Video Pendek Animasi & Ringkasan Indikator Utama BPS
"""
import os
import streamlit as st
from utils_bps import get_default_datasets, detect_years, render_character_sticker, find_asset_file

st.markdown("""
<div class="hero-box">
    <h1>🦎 Dashboard Big Data Sosial-Ekonomi Indonesia — Kelompok Cicak Salto 🍥</h1>
    <p>Eksplorasi Interaktif Data Badan Pusat Statistik (BPS): Tingkat Pengangguran Terbuka (TPT), Persentase Penduduk Miskin (P0), dan Gini Ratio.</p>
</div>
""", unsafe_allow_html=True)

# Stiker Karakter Animasi Lucu di Halaman Utama
s1, s2, s3 = st.columns(3)
with s1:
    render_character_sticker("naruto", "Dattebayo! Ayo cek pengangguran usia muda di Indonesia!", compact=True)
with s2:
    render_character_sticker("doraemon", "Dengan alat ajaib statistik, ketimpangan jadi terlihat jelas!", compact=True)
with s3:
    render_character_sticker("upin_ipin", "Betul, betul, betul! Datanya otomatis ter-update setiap tahun!", compact=True)

# --- VIDEO PENDEK ANIMASI PADA HOME ---
st.subheader("🎬 Video Animasi Intro — Kelompok Cicak Salto")
found_video = find_asset_file("animasi", (".mp4", ".webm", ".mov"))

col_vid, col_info = st.columns([2, 1])
with col_vid:
    if found_video:
        st.video(found_video, autoplay=True, muted=True, loop=True)
        st.caption(f"🎥 Memutar otomatis dari: `{found_video}` (Mei Mei • Susanti • Ehsan • Fizi)")
    else:
        st.warning("File `assets/animasi_intro.mp4` belum ditemukan. Silakan unggah melalui panel di samping.")

with col_info:
    with st.container(border=True):
        st.markdown("#### 🌟 Pemeran Animasi Kelompok")
        st.markdown("""
        - 👓 **Yuli** sebagai *Mei Mei*
        - 🌸 **Diska** sebagai *Susanti*
        - 🎀 **Ari** sebagai *Ehsan*
        - ⚡ **Reza** sebagai *Fizi*
        """)
        uploaded_vid = st.file_uploader("Ganti / Uji Video Intro (.mp4):", type=["mp4", "webm"], key="home_vid_upload")
        if uploaded_vid is not None:
            st.video(uploaded_vid)
        if os.path.exists("WELCOME_BIGDATA.png"):
            st.image("WELCOME_BIGDATA.png", use_container_width=True)

st.markdown("---")

# --- RINGKASAN INDIKATOR MAKRO (OTOMATIS MENGIKUTI TAHUN TERBARU DI DATASET) ---
df_tpt, df_p0, df_gini = get_default_datasets()

years_tpt = detect_years(df_tpt)
latest_tpt_yr = years_tpt[-1] if years_tpt else "2024"
prev_tpt_yr = years_tpt[-2] if len(years_tpt) >= 2 else latest_tpt_yr

col_tpt_now = f"{latest_tpt_yr}_Agustus"
col_tpt_prev = f"{prev_tpt_yr}_Agustus"

years_p0 = detect_years(df_p0, prefix="Total_")
latest_p0_yr = years_p0[-1] if years_p0 else "2024"
prev_p0_yr = years_p0[-2] if len(years_p0) >= 2 else latest_p0_yr

years_gini = detect_years(df_gini, prefix="Total_")
latest_gini_yr = years_gini[-1] if years_gini else "2024"
prev_gini_yr = years_gini[-2] if len(years_gini) >= 2 else latest_gini_yr

st.subheader(f"📌 Ringkasan Indikator Makro Sosial-Ekonomi BPS (Update Tahun {latest_p0_yr})")
st.caption("Angka ringkasan di bawah ini otomatis ter-update mengikuti dataset tahun terbaru pada sistem.")

col1, col2, col3 = st.columns(3)
with col1:
    mask_muda = df_tpt["Kelompok_Umur"].astype(str).str.contains("15-19", na=False)
    tpt_muda_now = df_tpt.loc[mask_muda, col_tpt_now].values[0] if (mask_muda.any() and col_tpt_now in df_tpt.columns) else 24.25
    tpt_muda_prev = df_tpt.loc[mask_muda, col_tpt_prev].values[0] if (mask_muda.any() and col_tpt_prev in df_tpt.columns) else 25.77
    delta_tpt = tpt_muda_now - tpt_muda_prev
    st.metric(
        label=f"👷 TPT Usia Muda 15–19 Thn ({latest_tpt_yr})",
        value=f"{tpt_muda_now:.2f}%",
        delta=f"{delta_tpt:+.2f}% vs {prev_tpt_yr}",
        delta_color="inverse"
    )
    st.caption("Kelompok umur muda (15–24 tahun) mendominasi pengangguran terbuka.")

with col2:
    p0_mean_now = df_p0[f"Total_{latest_p0_yr}"].mean() if f"Total_{latest_p0_yr}" in df_p0.columns else 9.75
    p0_mean_prev = df_p0[f"Total_{prev_p0_yr}"].mean() if f"Total_{prev_p0_yr}" in df_p0.columns else p0_mean_now
    delta_p0 = p0_mean_now - p0_mean_prev
    st.metric(
        label=f"📉 Rata-Rata Kemiskinan P0 ({latest_p0_yr})",
        value=f"{p0_mean_now:.2f}%",
        delta=f"{delta_p0:+.2f}% vs {prev_p0_yr}" if prev_p0_yr != latest_p0_yr else "Data Tahun Terbaru Aktif",
        delta_color="inverse" if prev_p0_yr != latest_p0_yr else "off"
    )
    st.caption("Perbandingan ketimpangan kemiskinan wilayah Perkotaan vs Perdesaan.")

with col3:
    gini_mean_now = df_gini[f"Total_{latest_gini_yr}"].mean() if f"Total_{latest_gini_yr}" in df_gini.columns else 0.348
    gini_mean_prev = df_gini[f"Total_{prev_gini_yr}"].mean() if f"Total_{prev_gini_yr}" in df_gini.columns else gini_mean_now
    delta_gini = gini_mean_now - gini_mean_prev
    st.metric(
        label=f"⚖️ Rata-Rata Rasio Gini ({latest_gini_yr})",
        value=f"{gini_mean_now:.3f}",
        delta=f"{delta_gini:+.3f} vs {prev_gini_yr}" if prev_gini_yr != latest_gini_yr else "Data Tahun Terbaru Aktif",
        delta_color="inverse" if prev_gini_yr != latest_gini_yr else "off"
    )
    st.caption("Mengukur ketimpangan pengeluaran penduduk (0 = merata sempurna).")

st.markdown("---")
st.subheader("🗂️ Ruang Lingkup Dataset & Tautan Resmi BPS")
c1, c2, c3 = st.columns(3)
with c1:
    with st.container(border=True):
        st.markdown("#### 1️⃣ TPT Kelompok Umur")
        st.write(
            "Mengukur persentase angkatan kerja yang belum terserap pasar kerja berdasarkan "
            "kelompok usia produktif (15–19 tahun hingga 60+ tahun) dari Survei Sakernas BPS."
        )
        st.link_button("🔗 Buka Tabel Resmi BPS", "https://share.google/puX8QiMLyhEuFklPZ", use_container_width=True)
with c2:
    with st.container(border=True):
        st.markdown("#### 2️⃣ Kemiskinan (P0) Provinsi")
        st.write(
            "Mengukur Headcount Index (P0), yaitu persentase penduduk di bawah Garis Kemiskinan (GK) "
            "menurut Provinsi serta klasifikasi Perkotaan & Perdesaan (Susenas BPS)."
        )
        st.link_button("🔗 Buka Tabel Resmi BPS", "https://share.google/6b5xEEExY7RtAR128", use_container_width=True)
with c3:
    with st.container(border=True):
        st.markdown("#### 3️⃣ Gini Ratio Provinsi")
        st.write(
            "Mengukur derajat ketidakmerataan distribusi pengeluaran penduduk di seluruh provinsi "
            "Indonesia pada wilayah Perkotaan, Perdesaan, serta gabungan (Susenas BPS)."
        )
        st.link_button("🔗 Buka Tabel Resmi BPS", "https://share.google/EoSrBpaAoIe0aZyTS", use_container_width=True)