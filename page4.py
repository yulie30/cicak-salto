#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 4: Profil Kelompok Cicak Salto, Foto Anggota & Dokumentasi Proyek Big Data
"""
import streamlit as st
from utils_bps import render_character_sticker, find_asset_file

st.title("👥 Profil Kelompok Cicak Salto & Dokumentasi Proyek")
st.caption("Praktikum Big Data (ELA6105) — Analisis Indikator Sosial-Ekonomi Badan Pusat Statistik (BPS)")

render_character_sticker(
    "cicak_salto",
    "Kenalan yuk dengan tim pengembang Dashboard Big Data dari Kelompok Cicak Salto!",
    compact=True
)

st.markdown("---")
st.subheader("🎓 Anggota Tim Pengembang")

anggota_list = [
    {
        "nama": "Yuliyanti",
        "nim": "021002405012",
        "peran": "Tanggung jawab Page 3 (Visualisasi & Analisis Plotly)",
        "karakter": "👓 Tim Mei Mei",
        "warna_border": "#EC4899",
        "warna_bg": "linear-gradient(180deg, #FCE7F3 0%, #FFFFFF 100%)",
        "keyword_foto": "yuliyanti",
        "emoji_avatar": "👩‍💻"
    },
    {
        "nama": "Muhamad Ari Fahriyansyah",
        "nim": "021002405013",
        "peran": "Tanggung jawab app.py, Auto-Update BPS & Page 4",
        "karakter": "🎀 Tim Ehsan",
        "warna_border": "#FF6B00",
        "warna_bg": "linear-gradient(180deg, #FFEDD5 0%, #FFFFFF 100%)",
        "keyword_foto": "ari",
        "emoji_avatar": "🧑‍💻"
    },
    {
        "nama": "Mohammad Alfa Reza",
        "nim": "021002405021",
        "peran": "Tanggung jawab Page 2 (Dataset & Metodologi BPS)",
        "karakter": "⚡ Tim Fizi",
        "warna_border": "#10B981",
        "warna_bg": "linear-gradient(180deg, #D1FAE5 0%, #FFFFFF 100%)",
        "keyword_foto": "alfa",
        "emoji_avatar": "👨‍💼"
    },
    {
        "nama": "Diska Yolanda",
        "nim": "021002405023",
        "peran": "Tanggung jawab Page 1 (Beranda, Video Intro & KPI)",
        "karakter": "🌸 Tim Susanti",
        "warna_border": "#3B82F6",
        "warna_bg": "linear-gradient(180deg, #DBEAFE 0%, #FFFFFF 100%)",
        "keyword_foto": "diska",
        "emoji_avatar": "👩‍🎓"
    }
]

cols = st.columns(4)
for idx, anggota in enumerate(anggota_list):
    with cols[idx]:
        card_html = (
            f'<div style="background:{anggota["warna_bg"]};border:3px solid {anggota["warna_border"]};'
            f'border-radius:18px;padding:14px;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,0.08);margin-bottom:10px;">'
            f'<span style="background:{anggota["warna_border"]};color:white;padding:4px 12px;border-radius:999px;'
            f'font-size:0.78rem;font-weight:800;">{anggota["karakter"]}</span>'
            f'<h4 style="margin:10px 0 4px 0;color:#0F172A;">{anggota["nama"]}</h4>'
            f'<p style="margin:0;font-weight:700;color:#475569;font-size:0.9rem;">NIM: {anggota["nim"]}</p></div>'
        )
        st.markdown(card_html, unsafe_allow_html=True)

        found_foto = find_asset_file(anggota["keyword_foto"], (".jpeg", ".jpg", ".png", ".webp"))
        up_foto = st.file_uploader(
            f"Ganti Foto {anggota['nama'].split()[0]}",
            type=["jpg", "jpeg", "png"],
            key=f"foto_member_{idx}"
        )

        if up_foto is not None:
            st.image(up_foto, caption=anggota["nama"], use_container_width=True)
        elif found_foto:
            st.image(found_foto, caption=anggota["nama"], use_container_width=True)
        else:
            empty_html = (
                f'<div style="background:#F8FAFC;border:2px dashed {anggota["warna_border"]};'
                f'border-radius:14px;padding:24px 10px;text-align:center;">'
                f'<div style="font-size:3.2rem;">{anggota["emoji_avatar"]}</div>'
                f'<p style="font-size:0.78rem;color:#64748B;margin:6px 0 0 0;">Foto belum ditemukan</p></div>'
            )
            st.markdown(empty_html, unsafe_allow_html=True)

        st.info(f"**Peran:** {anggota['peran']}")

st.markdown("---")
st.subheader("📚 Referensi Sumber Data Badan Pusat Statistik (BPS)")
st.markdown("""
1. **Tingkat Pengangguran Terbuka (TPT) Berdasarkan Kelompok Umur** — Survei Angkatan Kerja Nasional (Sakernas), Badan Pusat Statistik (BPS) Indonesia ([https://www.bps.go.id](https://www.bps.go.id)).
2. **Persentase Penduduk Miskin (P0) Menurut Provinsi dan Daerah** — Survei Sosial Ekonomi Nasional (Susenas), Badan Pusat Statistik (BPS) Indonesia ([https://www.bps.go.id](https://www.bps.go.id)).
3. **Gini Ratio Menurut Provinsi dan Daerah** — Survei Sosial Ekonomi Nasional (Susenas), Badan Pusat Statistik (BPS) Indonesia ([https://www.bps.go.id](https://www.bps.go.id)).
""")

st.success("✅ Aplikasi Kelompok Cicak Salto siap dipresentasikan untuk penilaian Tugas Kelompok Praktikum Big Data!")