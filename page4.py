#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 4: Profil Kelompok, Foto Anggota & Dokumentasi Proyek Big Data
"""
import os
import streamlit as st
from utils_bps import render_character_sticker

st.title("👥 Profil Kelompok & Dokumentasi Proyek")
st.caption("Praktikum Big Data (ELA6105) — Analisis Indikator Sosial-Ekonomi Badan Pusat Statistik (BPS)")

render_character_sticker(
    "upin_ipin",
    "Inilah tim hebat pengembang Dashboard Big Data BPS! Kenalan yuk!",
    compact=True
)

st.markdown("---")
st.subheader("🎓 Anggota Tim Pengembang")

anggota_list = [
    {
        "nama": "Yuliyanti",
        "nim": "021002405012",
        "peran": "Tanggung jawab Page 3 (Visualisasi & Analisis Plotly)",
        "karakter": "🔔 Tim Doraemon",
        "warna_border": "#0096C7",
        "warna_bg": "linear-gradient(180deg, #E0F2FE 0%, #FFFFFF 100%)",
        "foto_path": "assets/foto_yuliyanti.jpg",
        "emoji_avatar": "👩‍💻"
    },
    {
        "nama": "Muhamad Ari Fahriyansyah",
        "nim": "021002405013",
        "peran": "Tanggung jawab App.py, Auto-Update BPS & Page 4",
        "karakter": "🍥 Tim Naruto Uzumaki",
        "warna_border": "#FF6B00",
        "warna_bg": "linear-gradient(180deg, #FFEDD5 0%, #FFFFFF 100%)",
        "foto_path": "assets/foto_ari.jpg",
        "emoji_avatar": "🧑‍💻"
    },
    {
        "nama": "Mohammad Alfa Reza",
        "nim": "021002405021",
        "peran": "Tanggung jawab Page 2 (Dataset & Metodologi BPS)",
        "karakter": "💛 Tim Upin",
        "warna_border": "#F59E0B",
        "warna_bg": "linear-gradient(180deg, #FEF3C7 0%, #FFFFFF 100%)",
        "foto_path": "assets/foto_alfa.jpg",
        "emoji_avatar": "👨‍💼"
    },
    {
        "nama": "Diska Yolanda",
        "nim": "021002405023",
        "peran": "Tanggung jawab Page 1 (Beranda, Video Intro & KPI)",
        "karakter": "💙 Tim Ipin",
        "warna_border": "#3B82F6",
        "warna_bg": "linear-gradient(180deg, #DBEAFE 0%, #FFFFFF 100%)",
        "foto_path": "assets/foto_diska.jpg",
        "emoji_avatar": "👩‍🎓"
    }
]

cols = st.columns(4)
for idx, anggota in enumerate(anggota_list):
    with cols[idx]:
        st.markdown(f"""
        <div style="
            background: {anggota['warna_bg']};
            border: 3px solid {anggota['warna_border']};
            border-radius: 18px;
            padding: 14px;
            text-align: center;
            box-shadow: 0 6px 16px rgba(0,0,0,0.08);
            margin-bottom: 10px;
        ">
            <span style="
                background: {anggota['warna_border']};
                color: white;
                padding: 4px 12px;
                border-radius: 999px;
                font-size: 0.78rem;
                font-weight: 800;
            ">{anggota['karakter']}</span>
            <h4 style="margin: 10px 0 4px 0; color: #0F172A;">{anggota['nama']}</h4>
            <p style="margin: 0; font-weight: 700; color: #475569; font-size: 0.9rem;">NIM: {anggota['nim']}</p>
        </div>
        """, unsafe_allow_html=True)

        # Cek foto lokal (.jpg / .png) atau upload langsung
        alt_png = anggota["foto_path"].replace(".jpg", ".png")
        up_foto = st.file_uploader(
            f"Foto {anggota['nama'].split()[0]}",
            type=["jpg", "jpeg", "png"],
            key=f"foto_member_{idx}"
        )

        if up_foto is not None:
            st.image(up_foto, caption=anggota["nama"], use_container_width=True)
        elif os.path.exists(anggota["foto_path"]):
            st.image(anggota["foto_path"], caption=anggota["nama"], use_container_width=True)
        elif os.path.exists(alt_png):
            st.image(alt_png, caption=anggota["nama"], use_container_width=True)
        else:
            st.markdown(f"""
            <div style="
                background: #F8FAFC;
                border: 2px dashed {anggota['warna_border']};
                border-radius: 14px;
                padding: 24px 10px;
                text-align: center;
            ">
                <div style="font-size: 3.2rem;">{anggota['emoji_avatar']}</div>
                <p style="font-size: 0.78rem; color: #64748B; margin: 6px 0 0 0;">
                    Simpan foto di <code>{anggota['foto_path']}</code>
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.info(f"**Peran:** {anggota['peran']}")

st.markdown("---")
st.subheader("📚 Referensi Sumber Data Badan Pusat Statistik (BPS)")
st.markdown("""
1. **Tingkat Pengangguran Terbuka (TPT) Berdasarkan Kelompok Umur** — Survei Angkatan Kerja Nasional (Sakernas), Badan Pusat Statistik (BPS) Indonesia ([https://www.bps.go.id](https://www.bps.go.id)).
2. **Persentase Penduduk Miskin (P0) Menurut Provinsi dan Daerah** — Survei Sosial Ekonomi Nasional (Susenas), Badan Pusat Statistik (BPS) Indonesia ([https://www.bps.go.id](https://www.bps.go.id)).
3. **Gini Ratio Menurut Provinsi dan Daerah** — Survei Sosial Ekonomi Nasional (Susenas), Badan Pusat Statistik (BPS) Indonesia ([https://www.bps.go.id](https://www.bps.go.id)).
""")

st.success("✅ Aplikasi lengkap dengan dokumentasi sumber data, foto step-by-step, video animasi, foto anggota, dan sistem auto-update tahunan siap dipresentasikan!")