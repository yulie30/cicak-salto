#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aplikasi Dashboard Big Data - Analisis Indikator Sosial-Ekonomi Indonesia (BPS)
Kelompok Cicak Salto | Mata Kuliah: Praktikum Big Data (ELA6105)
"""
import streamlit as st
from utils_bps import get_default_datasets, detect_years, render_character_sticker

st.set_page_config(
    page_title="Dashboard BPS | Kelompok Cicak Salto",
    page_icon="🦎",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @keyframes floatMascot {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-6px) rotate(2.5deg); }
    }
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .float-mascot {
        animation: floatMascot 2.6s ease-in-out infinite;
    }

    /* Latar Belakang Ceria Penuh Warna */
    .stApp {
        background: linear-gradient(180deg, #FFFDF7 0%, #EFF6FF 50%, #FFF7ED 100%);
    }

    /* Sidebar Tema Konoha & Doraemon */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F172A 0%, #1E3A8A 55%, #0284C7 100%);
        color: #F8FAFC;
        border-right: 4px solid #FACC15;
    }
    [data-testid="stSidebar"] * {
        color: #F8FAFC !important;
    }

    /* Kartu KPI Warna-Warni */
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #FFFFFF 0%, #F8FAFC 100%);
        border: 2px solid #38BDF8;
        border-left: 8px solid #FF6B00;
        padding: 16px 20px;
        border-radius: 16px;
        box-shadow: 0 8px 18px -3px rgba(2, 132, 199, 0.14);
        transition: transform 0.2s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: #EC4899;
    }
    div[data-testid="stMetricLabel"] {
        font-weight: 700;
        color: #1E3A8A !important;
    }
    div[data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-weight: 800;
    }

    /* Hero Banner Animasi */
    .hero-box {
        background: linear-gradient(120deg, #FF6B00, #EC4899, #0096C7, #F59E0B);
        background-size: 300% 300%;
        animation: gradientShift 8s ease infinite;
        padding: 26px 32px;
        border-radius: 22px;
        border: 4px solid #FFFFFF;
        color: white;
        margin-bottom: 22px;
        box-shadow: 0 12px 28px rgba(236, 72, 153, 0.22);
    }
    .hero-box h1 {
        color: #FFFFFF !important;
        margin: 0 0 8px 0;
        font-size: 2rem;
        font-weight: 900;
        text-shadow: 2px 2px 6px rgba(0, 0, 0, 0.25);
    }
    .hero-box p {
        color: #FFFBEB !important;
        margin: 0;
        font-size: 1.05rem;
        font-weight: 600;
    }
    button[data-baseweb="tab"] {
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

pages = [
    st.Page("page1.py", title="Beranda & Video Intro", icon="🏠", default=True),
    st.Page("page2.py", title="Dataset, Sumber & Update BPS", icon="📊"),
    st.Page("page3.py", title="Visualisasi & Analisis", icon="📈"),
    st.Page("page4.py", title="Profil Kelompok Cicak Salto", icon="👥")
]

pg = st.navigation(pages, position="sidebar", expanded=True)

df_tpt, df_p0, df_gini = get_default_datasets()
tahun_terbaru = max(detect_years(df_p0) or ["2024"])

with st.sidebar:
    st.markdown("### 🦎 Kelompok Cicak Salto")
    render_character_sticker(
        "doraemon",
        f"Kantong Ajaib Big Data! Data BPS aktif s.d. Tahun {tahun_terbaru}!",
        compact=True
    )
    st.caption("📚 **Sumber Data Resmi:**\nBadan Pusat Statistik (BPS) Indonesia")
    st.caption("🛠️ **Mata Kuliah:**\nPraktikum Big Data (ELA6105)")

pg.run()