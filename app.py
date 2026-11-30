#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aplikasi Dashboard Big Data - Analisis Indikator Sosial-Ekonomi Indonesia (BPS)
Mata Kuliah: Praktikum Big Data (ELA6105)
"""

import streamlit as st

st.set_page_config(
    page_title="Dashboard Sosial-Ekonomi BPS | Kelompok Big Data",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    [data-testid="stSidebar"] {
        background-color: #0F172A;
        color: #F8FAFC;
    }
    [data-testid="stSidebar"] * {
        color: #F8FAFC !important;
    }
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        padding: 16px 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    div[data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #475569 !important;
    }
    div[data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-weight: 700;
    }
    .hero-box {
        background: linear-gradient(135deg, #1E3A8A 0%, #0284C7 100%);
        padding: 28px 32px;
        border-radius: 16px;
        color: white;
        margin-bottom: 24px;
        box-shadow: 0 10px 15px -3px rgba(30, 58, 138, 0.2);
    }
    .hero-box h1 {
        color: white !important;
        margin: 0 0 8px 0;
        font-size: 2rem;
    }
    .hero-box p {
        color: #E0F2FE !important;
        margin: 0;
        font-size: 1.05rem;
    }
</style>
""", unsafe_allow_html=True)

pages = [
    st.Page("page1.py", title="Beranda & Ringkasan", icon="🏠", default=True),
    st.Page("page2.py", title="Dataset Statistik BPS", icon="📊"),
    st.Page("page3.py", title="Visualisasi & Analisis", icon="📈"),
    st.Page("page4.py", title="Profil Kelompok", icon="👥")
]

pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

with st.sidebar:
    st.markdown("---")
    st.caption("📚 **Sumber Data Resmi:**\nBadan Pusat Statistik (BPS) Indonesia")
    st.caption("🛠️ **Mata Kuliah:**\nPraktikum Big Data (ELA6105)")

pg.run()


