#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 3: Visualisasi & Analisis Interaktif Plotly (Otomatis Mengikuti Tahun Terbaru)
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from utils_bps import get_default_datasets, detect_years, render_character_sticker

st.title("📈 Visualisasi & Analisis Interaktif Big Data BPS")
st.caption("Eksplorasi visual pola pengangguran usia muda, disparitas kemiskinan desa-kota, dan ketimpangan antarprovinsi.")

df_tpt, df_p0, df_gini = get_default_datasets()

tab_v1, tab_v2, tab_v3, tab_v4 = st.tabs([
    "📊 Tren TPT Kelompok Umur",
    "🏘️ Kemiskinan Kota vs Desa (P0)",
    "⚖️ Peringkat Gini Ratio",
    "🔍 Analisis Korelasi P0 vs Gini"
])

# --- TAB V1: TPT KELOMPOK UMUR ---
with tab_v1:
    st.subheader("Perbandingan Tingkat Pengangguran Terbuka (TPT) Menurut Kelompok Umur")
    opsi_tahun_tpt = [c for c in df_tpt.columns if "_Agustus" in str(c)]
    tahun_pilihan = st.multiselect(
        "Pilih Tahun Survei Sakernas (Agustus):",
        options=opsi_tahun_tpt,
        default=opsi_tahun_tpt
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
            color_discrete_sequence=["#94A3B8", "#38BDF8", "#0284C7", "#FF6B00", "#10B981"]
        )
        fig_tpt.update_layout(xaxis_title="Kelompok Umur (Tahun)", yaxis_title="TPT (%)", hovermode="x unified")
        st.plotly_chart(fig_tpt, use_container_width=True)

        render_character_sticker(
            "naruto",
            "Insight Ekonomi: Pengangguran terbuka terkonsentrasi tinggi pada kelompok usia muda 15–19 dan 20–24 tahun (transisi lulus sekolah/kuliah ke dunia kerja)!",
            compact=True
        )
    else:
        st.warning("Silakan pilih minimal satu tahun untuk menampilkan grafik.")

# --- TAB V2: KEMISKINAN KOTA VS DESA (P0) ---
with tab_v2:
    st.subheader("Disparitas Persentase Penduduk Miskin (P0): Perkotaan vs Perdesaan")
    years_p0 = detect_years(df_p0, prefix="Total_")
    pilih_yr_p0 = st.selectbox("Pilih Tahun Publikasi Kemiskinan (P0):", options=years_p0, index=len(years_p0) - 1)

    top_n_p0 = st.slider("Tampilkan N Provinsi dengan Kemiskinan Total Tertinggi:", min_value=5, max_value=len(df_p0), value=min(12, len(df_p0)))
    col_tot_p0 = f"Total_{pilih_yr_p0}"
    col_kota_p0 = f"Perkotaan_{pilih_yr_p0}"
    col_desa_p0 = f"Perdesaan_{pilih_yr_p0}"

    df_p0_top = df_p0.sort_values(by=col_tot_p0, ascending=False).head(top_n_p0)
    df_p0_melt = df_p0_top.melt(
        id_vars="Provinsi",
        value_vars=[col_kota_p0, col_desa_p0],
        var_name="Wilayah",
        value_name="Persentase_Miskin (%)"
    )
    fig_p0 = px.bar(
        df_p0_melt,
        x="Provinsi",
        y="Persentase_Miskin (%)",
        color="Wilayah",
        barmode="group",
        title=f"Top {top_n_p0} Provinsi ({pilih_yr_p0}): Kemiskinan Perkotaan vs Perdesaan (%)",
        color_discrete_map={col_kota_p0: "#0096C7", col_desa_p0: "#FF6B00"}
    )
    fig_p0.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(fig_p0, use_container_width=True)

    render_character_sticker(
        "upin_ipin",
        "Betul, betul, betul! Di hampir seluruh provinsi (terutama Papua dan NTT), tingkat kemiskinan di Perdesaan jauh lebih tinggi dibanding Perkotaan!",
        compact=True
    )

# --- TAB V3: PERINGKAT GINI RATIO ---
with tab_v3:
    st.subheader("Peringkat Ketimpangan Pengeluaran (Gini Ratio) Menurut Provinsi")
    years_gini = detect_years(df_gini, prefix="Total_")
    pilih_yr_gini = st.selectbox("Pilih Tahun Publikasi Gini Ratio:", options=years_gini, index=len(years_gini) - 1)

    kategori_gini = st.radio(
        "Pilih Klasifikasi Wilayah:",
        options=[f"Total_{pilih_yr_gini}", f"Perkotaan_{pilih_yr_gini}", f"Perdesaan_{pilih_yr_gini}"],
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
        color_continuous_scale="Turbo",
        title=f"Peringkat Gini Ratio Provinsi ({kategori_gini})"
    )
    fig_gini.update_layout(height=550, xaxis_title="Indeks Gini (0 - 1)", yaxis_title="")
    st.plotly_chart(fig_gini, use_container_width=True)

    render_character_sticker(
        "doraemon",
        "Insight Ekonomi: Provinsi pusat urbanisasi dan jasa tinggi seperti DI Yogyakarta, DKI Jakarta, dan Jawa Barat memiliki Gini Ratio lebih tinggi!",
        compact=True
    )

# --- TAB V4: ANALISIS KORELASI P0 VS GINI ---
with tab_v4:
    st.subheader("Pemetaan Kuadran: Persentase Penduduk Miskin (P0) vs Gini Ratio")
    common_years = sorted(list(set(detect_years(df_p0, "Total_")) & set(detect_years(df_gini, "Total_"))))
    pilih_yr_corr = st.selectbox("Pilih Tahun Analisis Kuadran:", options=common_years, index=len(common_years) - 1)

    df_merge = pd.merge(
        df_p0[["Provinsi", f"Total_{pilih_yr_corr}"]].rename(columns={f"Total_{pilih_yr_corr}": "Kemiskinan_P0"}),
        df_gini[["Provinsi", f"Total_{pilih_yr_corr}"]].rename(columns={f"Total_{pilih_yr_corr}": "Gini_Ratio"}),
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
        title=f"Hubungan Tingkat Kemiskinan (P0) dan Ketimpangan (Gini Ratio) Tahun {pilih_yr_corr}"
    )
    fig_scatter.update_traces(textposition="top center")
    fig_scatter.add_hline(y=df_merge["Gini_Ratio"].mean(), line_dash="dash", line_color="red", annotation_text="Rata-rata Gini")
    fig_scatter.add_vline(x=df_merge["Kemiskinan_P0"].mean(), line_dash="dash", line_color="blue", annotation_text="Rata-rata P0")
    fig_scatter.update_layout(height=550, xaxis_title="Persentase Penduduk Miskin P0 (%)", yaxis_title="Gini Ratio")
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.info("📌 **Analisis Kuadran:** Provinsi di kuadran kanan atas memiliki tingkat kemiskinan (P0) sekaligus ketimpangan (Gini Ratio) di atas rata-rata nasional sehingga memerlukan prioritas intervensi ganda.")