#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 3: Visualisasi & Analisis Interaktif Plotly
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from page2 import get_default_datasets

st.title("📈 Visualisasi & Analisis Interaktif Big Data BPS")
st.caption("Eksplorasi visual pola pengangguran usia muda, disparitas kemiskinan desa-kota, dan ketimpangan antarprovinsi.")

df_tpt, df_p0, df_gini = get_default_datasets()

tab_v1, tab_v2, tab_v3, tab_v4 = st.tabs([
    "📊 Tren TPT Kelompok Umur",
    "🏘️ Kemiskinan Kota vs Desa (P0)",
    "⚖️ Peringkat Gini Ratio",
    "🔍 Analisis Korelasi P0 vs Gini"
])

with tab_v1:
    st.subheader("Perbandingan Tingkat Pengangguran Terbuka (TPT) Menurut Kelompok Umur")
    tahun_pilihan = st.multiselect(
        "Pilih Tahun Survei Sakernas (Agustus):",
        options=["2022_Agustus", "2023_Agustus", "2024_Agustus"],
        default=["2022_Agustus", "2023_Agustus", "2024_Agustus"]
    )
    if tahun_pilihan:
        df_tpt_melt = df_tpt.melt(
            id_vars="Kelompok_Umur",
            value_vars=tahun_pilihan,
            var_name="Tahun",
            value_name="TPT (%)"
        )
        fig_tpt = px.bar(
            df_tpt_melt,
            x="Kelompok_Umur",
            y="TPT (%)",
            color="Tahun",
            barmode="group",
            text_auto=".1f",
            title="Tingkat Pengangguran Terbuka Berdasarkan Kelompok Umur (%)",
            color_discrete_sequence=["#94A3B8", "#38BDF8", "#1E3A8A"]
        )
        fig_tpt.update_layout(xaxis_title="Kelompok Umur (Tahun)", yaxis_title="TPT (%)", hovermode="x unified")
        st.plotly_chart(fig_tpt, use_container_width=True)
        st.info("📌 **Insight Ekonomi:** Pengangguran terbuka terkonsentrasi sangat tinggi pada kelompok usia muda **15–19 tahun** dan **20–24 tahun** (transisi lulus sekolah/kuliah ke dunia kerja), lalu turun tajam pada usia dewasa.")
    else:
        st.warning("Silakan pilih minimal satu tahun untuk menampilkan grafik.")

with tab_v2:
    st.subheader("Disparitas Persentase Penduduk Miskin (P0): Perkotaan vs Perdesaan")
    top_n_p0 = st.slider("Tampilkan N Provinsi dengan Kemiskinan Total Tertinggi:", min_value=5, max_value=20, value=12)
    df_p0_top = df_p0.sort_values(by="Total_2024", ascending=False).head(top_n_p0)
    
    df_p0_melt = df_p0_top.melt(
        id_vars="Provinsi",
        value_vars=["Perkotaan_2024", "Perdesaan_2024"],
        var_name="Wilayah",
        value_name="Persentase_Miskin (%)"
    )
    fig_p0 = px.bar(
        df_p0_melt,
        x="Provinsi",
        y="Persentase_Miskin (%)",
        color="Wilayah",
        barmode="group",
        title=f"Top {top_n_p0} Provinsi: Perbandingan Kemiskinan Perkotaan vs Perdesaan (%)",
        color_discrete_map={"Perkotaan_2024": "#0284C7", "Perdesaan_2024": "#F59E0B"}
    )
    fig_p0.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(fig_p0, use_container_width=True)
    st.info("📌 **Insight Ekonomi:** Hampir di seluruh provinsi (terutama Papua dan NTT), tingkat kemiskinan di wilayah **Perdesaan** jauh lebih tinggi dibandingkan wilayah **Perkotaan**.")

with tab_v3:
    st.subheader("Peringkat Ketimpangan Pengeluaran (Gini Ratio) Menurut Provinsi")
    kategori_gini = st.radio(
        "Pilih Klasifikasi Wilayah:",
        options=["Total_2024", "Perkotaan_2024", "Perdesaan_2024"],
        horizontal=True
    )
    df_gini_sorted = df_gini[df_gini[kategori_gini] > 0].sort_values(by=kategori_gini, ascending=True)
    fig_gini = px.bar(
        df_gini_sorted,
        x=kategori_gini,
        y="Provinsi",
        orientation="h",
        text_auto=".3f",
        color=kategori_gini,
        color_continuous_scale="Blues",
        title=f"Peringkat Gini Ratio Provinsi ({kategori_gini})"
    )
    fig_gini.update_layout(height=550, xaxis_title="Indeks Gini (0 - 1)", yaxis_title="")
    st.plotly_chart(fig_gini, use_container_width=True)
    st.info("📌 **Insight Ekonomi:** Provinsi dengan pusat urbanisasi dan jasa tinggi seperti **DI Yogyakarta, DKI Jakarta, dan Jawa Barat** cenderung memiliki Gini Ratio lebih tinggi dibanding provinsi lain.")

with tab_v4:
    st.subheader("Pemetaan Kuadran: Persentase Penduduk Miskin (P0) vs Gini Ratio")
    df_merge = pd.merge(
        df_p0[["Provinsi", "Total_2024"]].rename(columns={"Total_2024": "Kemiskinan_P0"}),
        df_gini[["Provinsi", "Total_2024"]].rename(columns={"Total_2024": "Gini_Ratio"}),
        on="Provinsi"
    )
    fig_scatter = px.scatter(
        df_merge,
        x="Kemiskinan_P0",
        y="Gini_Ratio",
        text="Provinsi",
        size="Kemiskinan_P0",
        color="Gini_Ratio",
        color_continuous_scale="Viridis",
        title="Hubungan Tingkat Kemiskinan (P0) dan Ketimpangan (Gini Ratio) Antarprovinsi"
    )
    fig_scatter.update_traces(textposition="top center")
    fig_scatter.add_hline(y=df_merge["Gini_Ratio"].mean(), line_dash="dash", line_color="red", annotation_text="Rata-rata Gini")
    fig_scatter.add_vline(x=df_merge["Kemiskinan_P0"].mean(), line_dash="dash", line_color="blue", annotation_text="Rata-rata P0")
    fig_scatter.update_layout(height=550, xaxis_title="Persentase Penduduk Miskin P0 (%)", yaxis_title="Gini Ratio")
    st.plotly_chart(fig_scatter, use_container_width=True)

st.info("Provinsi di kuadran kanan atas memiliki tingkat kemiskinan (P0) sekaligus ketimpangan (Gini Ratio) di atas rata-rata nasional sehingga memerlukan prioritas intervensi ganda.")