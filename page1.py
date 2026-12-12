#! /usr/bin/env python3
# -- coding: utf-8 --
"""
Halaman 1: Beranda, Video Pendek Animasi & Ringkasan Indikator Utama BPS
"""
import os
import streamlit as st
from utils_bps import get_default_datasets, detect_years, render_character_sticker

st.markdown("""
<div class="hero-box">
    <h1>🍥 Dashboard Analisis Kesejahteraan & Ketenagakerjaan Indonesia 🔔</h1>
    <p>Eksplorasi Big Data Statistik Badan Pusat Statistik (BPS): Tingkat Pengangguran Terbuka (TPT), Persentase Penduduk Miskin (P0), dan Gini Ratio.</p>
</div>
""", unsafe_allow_html=True)

# Baris Stiker Karakter Lucu di Halaman Utama
s1, s2, s3 = st.columns(3)
with s1:
    render_character_sticker("naruto", "Dattebayo! Ayo cek pengangguran usia muda di Indonesia!", compact=True)
with s2:
    render_character_sticker("doraemon", "Dengan alat ajaib statistik, ketimpangan jadi terlihat jelas!", compact=True)
with s3:
    render_character_sticker("upin_ipin", "Betul, betul, betul! Datanya ter-update setiap tahun!", compact=True)

# --- BAGIAN VIDEO PENDEK ANIMASI PADA HOME ---
st.subheader("🎬 Video Animasi Pembuka Dashboard Big Data")
video_paths = ["assets/animasi_intro.mp4", "animasi_intro.mp4", "assets/animasi_intro.webm"]
found_video = next((p for p in video_paths if os.path.exists(p)), None)

col_vid, col_info = st.columns([2, 1])
with col_vid:
    if found_video:
        st.video(found_video, autoplay=True, muted=True, loop=True)
    else:
        # Panggung Animasi CSS Interaktif jika file animasi_intro.mp4 belum ditaruh di folder assets/
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #1E1B4B 0%, #0284C7 50%, #F59E0B 100%);
            border-radius: 20px;
            padding: 28px;
            border: 4px solid #FFD166;
            text-align: center;
            color: white;
            box-shadow: 0 10px 25px rgba(0,0,0,0.18);
        ">
            <div class="float-mascot" style="font-size: 3.4rem; margin-bottom: 8px;">
                🍥 🤖 👦🏽👦🏽 📊
            </div>
            <h3 style="color:#FEF08A; margin:0 0 8px 0;">Selamat Datang di Portal Big Data Kelompok Kami!</h3>
            <p style="color:#FFFFFF; font-size:0.96rem; margin-bottom:12px;">
                Visualisasi Interaktif Data Resmi <b>Badan Pusat Statistik (BPS)</b> untuk Mata Kuliah <b>Praktikum Big Data (ELA6105)</b>.
            </p>
            <span style="background:#FF6B00; padding:6px 14px; border-radius:999px; font-weight:700; font-size:0.82rem;">
                💡 Letakkan file <code>assets/animasi_intro.mp4</code> untuk memutar video animasi MP4 otomatis!
            </span>
        </div>
        """, unsafe_allow_html=True)

with col_info:
    with st.container(border=True):
        st.markdown("#### 🎥 Putar / Uji Video Animasi")
        st.caption("Unggah video animasi pendek (`.mp4`) secara langsung atau simpan sebagai `assets/animasi_intro.mp4`.")
        uploaded_vid = st.file_uploader("Pilih file video (.mp4)", type=["mp4", "webm"], key="home_vid_upload")
        if uploaded_vid is not None:
            st.video(uploaded_vid)
        if os.path.exists("WELCOME_BIGDATA.png"):
            st.image("WELCOME_BIGDATA.png", use_container_width=True)

st.markdown("---")

# --- RINGKASAN INDIKATOR MAKRO (OTOMATIS MENGIKUTI TAHUN TERBARU DI DATASET) ---
df_tpt, df_p0, df_gini = get_default_datasets()

years_tpt = detect_years(df_tpt)
latest_tpt_yr = years_tpt[-1] if years_tpt else "2025"
prev_tpt_yr = years_tpt[-2] if len(years_tpt) >= 2 else latest_tpt_yr

col_tpt_now = f"{latest_tpt_yr}_Agustus"
col_tpt_prev = f"{prev_tpt_yr}_Agustus"

years_p0 = detect_years(df_p0, prefix="Total_")
latest_p0_yr = years_p0[-1] if years_p0 else "2025"
prev_p0_yr = years_p0[-2] if len(years_p0) >= 2 else latest_p0_yr

years_gini = detect_years(df_gini, prefix="Total_")
latest_gini_yr = years_gini[-1] if years_gini else "2025"
prev_gini_yr = years_gini[-2] if len(years_gini) >= 2 else latest_gini_yr

st.subheader(f"📌 Ringkasan Indikator Makro Sosial-Ekonomi BPS (Update Tahun {latest_p0_yr})")
st.caption("Angka ringkasan di bawah ini otomatis ter-update mengikuti dataset tahun terbaru pada sistem.")

col1, col2, col3 = st.columns(3)
with col1:
    tpt_muda_now = df_tpt.loc[df_tpt["Kelompok_Umur"] == "15-19", col_tpt_now].values[0] if col_tpt_now in df_tpt.columns else 23.40
    tpt_muda_prev = df_tpt.loc[df_tpt["Kelompok_Umur"] == "15-19", col_tpt_prev].values[0] if col_tpt_prev in df_tpt.columns else 24.25
    delta_tpt = tpt_muda_now - tpt_muda_prev
    st.metric(
        label=f"👷 TPT Usia Muda 15–19 Thn ({latest_tpt_yr})",
        value=f"{tpt_muda_now:.2f}%",
        delta=f"{delta_tpt:+.2f}% vs {prev_tpt_yr}",
        delta_color="inverse"
    )
    st.caption("Kelompok umur muda mendominasi tingkat pengangguran terbuka.")

with col2:
    p0_mean_now = df_p0[f"Total_{latest_p0_yr}"].mean() if f"Total_{latest_p0_yr}" in df_p0.columns else 8.57
    p0_mean_prev = df_p0[f"Total_{prev_p0_yr}"].mean() if f"Total_{prev_p0_yr}" in df_p0.columns else 9.03
    delta_p0 = p0_mean_now - p0_mean_prev
    st.metric(
        label=f"📉 Rata-Rata Kemiskinan P0 ({latest_p0_yr})",
        value=f"{p0_mean_now:.2f}%",
        delta=f"{delta_p0:+.2f}% vs {prev_p0_yr}",
        delta_color="inverse"
    )
    st.caption("Perbandingan ketimpangan kemiskinan wilayah Perkotaan vs Perdesaan.")

with col3:
    gini_mean_now = df_gini[f"Total_{latest_gini_yr}"].mean() if f"Total_{latest_gini_yr}" in df_gini.columns else 0.342
    gini_mean_prev = df_gini[f"Total_{prev_gini_yr}"].mean() if f"Total_{prev_gini_yr}" in df_gini.columns else 0.348
    delta_gini = gini_mean_now - gini_mean_prev
    st.metric(
        label=f"⚖️ Rata-Rata Rasio Gini ({latest_gini_yr})",
        value=f"{gini_mean_now:.3f}",
        delta=f"{delta_gini:+.3f} vs {prev_gini_yr}",
        delta_color="inverse"
    )
    st.caption("Mengukur tingkat ketimpangan pengeluaran penduduk (0 = merata sempurna).")

st.markdown("---")
st.subheader("🗂️ Ruang Lingkup Dataset & Sumber Resmi BPS")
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
            "Mengukur Headcount Index (P0), yaitu persentase penduduk yang berada di bawah "
            "Garis Kemiskinan (GK) menurut Provinsi serta klasifikasi Perkotaan & Perdesaan (Susenas)."
        )
        st.link_button("🔗 Buka Tabel Resmi BPS", "https://share.google/6b5xEEExY7RtAR128", use_container_width=True)
with c3:
    with st.container(border=True):
        st.markdown("#### 3️⃣ Gini Ratio Provinsi")
        st.write(
            "Mengukur derajat ketidakmerataan distribusi pengeluaran penduduk di seluruh provinsi "
            "Indonesia pada wilayah Perkotaan, Perdesaan, serta gabungan (Susenas)."
        )
        st.link_button("🔗 Buka Tabel Resmi BPS", "https://share.google/EoSrBpaAoIe0aZyTS", use_container_width=True)