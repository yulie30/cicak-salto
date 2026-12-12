#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modul Utilitas Kelompok Cicak Salto:
Auto-Update Data BPS Tahunan, Deteksi Aset (.jpeg/.jpg/.png/.mp4), & Stiker Karakter Animasi
"""
import os
import re
import base64
import requests
import pandas as pd
import streamlit as st

FILE_TPT = "bps_tpt_kelompok_umur.csv"
FILE_P0 = "bps_kemiskinan_p0_provinsi.csv"
FILE_GINI = "bps_gini_ratio_provinsi.csv"


def _default_fallback_data():
    """Dataset cadangan multi-tahun jika file CSV lokal belum terbaca."""
    df_tpt = pd.DataFrame({
        "Kelompok_Umur": [
            "15-19", "20-24", "25-29", "30-34", "35-39",
            "40-44", "45-49", "50-54", "55-59", "60+"
        ],
        "2022_Agustus": [29.08, 17.02, 7.21, 3.74, 2.55, 2.18, 2.04, 1.96, 1.85, 2.85],
        "2023_Agustus": [25.77, 16.85, 6.95, 3.52, 2.38, 2.05, 1.91, 1.82, 1.74, 1.28],
        "2024_Agustus": [24.25, 15.34, 6.48, 3.29, 2.21, 1.92, 1.79, 1.68, 1.61, 1.15]
    })

    provinsi_list = [
        "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Jambi",
        "Sumatera Selatan", "Bengkulu", "Lampung", "DKI Jakarta", "Jawa Barat",
        "Jawa Tengah", "DI Yogyakarta", "Jawa Timur", "Banten", "Bali",
        "Nusa Tenggara Barat", "Nusa Tenggara Timur", "Kalimantan Barat",
        "Sulawesi Selatan", "Papua"
    ]

    df_p0 = pd.DataFrame({
        "Provinsi": provinsi_list,
        "Perkotaan_2024": [9.45, 7.62, 4.78, 5.42, 8.85, 10.12, 13.10, 8.15, 4.30, 7.12, 9.48, 10.25, 7.55, 5.45, 3.65, 12.85, 8.65, 4.42, 4.65, 4.82],
        "Perdesaan_2024": [16.82, 9.15, 7.12, 7.88, 6.45, 12.05, 14.22, 12.40, 0.00, 9.85, 11.92, 12.80, 13.45, 7.62, 5.12, 13.15, 23.45, 7.95, 11.20, 26.80],
        "Total_2024":     [14.23, 8.15, 5.97, 6.67, 7.10, 10.97, 13.56, 10.69, 4.30, 7.46, 10.47, 10.83, 9.79, 5.84, 4.00, 12.91, 19.48, 6.32, 8.06, 17.26]
    })

    df_gini = pd.DataFrame({
        "Provinsi": provinsi_list,
        "Perkotaan_2024": [0.328, 0.326, 0.312, 0.335, 0.348, 0.354, 0.365, 0.334, 0.423, 0.428, 0.391, 0.445, 0.388, 0.368, 0.369, 0.382, 0.324, 0.338, 0.395, 0.315],
        "Perdesaan_2024": [0.271, 0.258, 0.254, 0.281, 0.289, 0.298, 0.295, 0.286, 0.000, 0.318, 0.315, 0.342, 0.312, 0.294, 0.311, 0.329, 0.298, 0.284, 0.338, 0.412],
        "Total_2024":     [0.294, 0.297, 0.287, 0.306, 0.315, 0.331, 0.328, 0.303, 0.423, 0.412, 0.364, 0.435, 0.365, 0.359, 0.356, 0.361, 0.316, 0.311, 0.377, 0.396]
    })
    return df_tpt, df_p0, df_gini


@st.cache_data(ttl=86400)
def get_default_datasets():
    """Memuat dataset lokal BPS dan otomatis refresh cache setiap 24 jam."""
    fb_tpt, fb_p0, fb_gini = _default_fallback_data()
    try:
        df_tpt = pd.read_csv(FILE_TPT, sep=None, engine="python") if os.path.exists(FILE_TPT) else fb_tpt
    except Exception:
        df_tpt = fb_tpt

    try:
        df_p0 = pd.read_csv(FILE_P0, sep=None, engine="python") if os.path.exists(FILE_P0) else fb_p0
    except Exception:
        df_p0 = fb_p0

    try:
        df_gini = pd.read_csv(FILE_GINI, sep=None, engine="python") if os.path.exists(FILE_GINI) else fb_gini
    except Exception:
        df_gini = fb_gini

    return df_tpt, df_p0, df_gini


def detect_years(df: pd.DataFrame, prefix: str = ""):
    """Mendeteksi tahun yang tersedia pada kolom dataset secara otomatis."""
    years = set()
    for col in df.columns:
        if prefix and not str(col).startswith(prefix):
            continue
        match = re.search(r"(20\d{2})", str(col))
        if match:
            years.add(match.group(1))
    return sorted(list(years))


def save_updated_dataset(jenis: str, df_new: pd.DataFrame):
    """Menyimpan pembaruan dataset tahunan ke CSV lokal dan membersihkan cache."""
    target_map = {"TPT": FILE_TPT, "P0": FILE_P0, "GINI": FILE_GINI}
    filename = target_map[jenis]
    df_new.to_csv(filename, index=False)
    st.cache_data.clear()
    return filename


def fetch_bps_webapi(api_key: str, domain: str = "0000", var_id: str = "543", tahun_id: str = ""):
    """Menarik data langsung dari WebAPI Resmi BPS (https://webapi.bps.go.id)."""
    base_url = f"https://webapi.bps.go.id/v1/api/list/model/data/lang/ind/domain/{domain}/var/{var_id}"
    if tahun_id:
        base_url += f"/th/{tahun_id}"
    base_url += f"/key/{api_key.strip()}"
    headers = {"User-Agent": "Mozilla/5.0 (CicakSalto-BigData-BPS/1.0)"}
    resp = requests.get(base_url, headers=headers, timeout=20)
    resp.raise_for_status()
    return resp.json()


def find_asset_file(keyword: str, extensions: tuple):
    """Mencari file video/foto di folder assets/ maupun folder utama."""
    for folder in ["assets", "."]:
        if not os.path.exists(folder):
            continue
        for fname in os.listdir(folder):
            fname_lower = fname.lower()
            if keyword.lower() in fname_lower and fname_lower.endswith(extensions):
                return os.path.join(folder, fname)
    return None


def render_html_clean(raw_html: str):
    """Menghapus spasi awal tiap baris agar st.markdown merender HTML/SVG sebagai visual, bukan blok kode."""
    cleaned = "\n".join(line.strip() for line in raw_html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def render_character_sticker(character: str, quote: str, compact: bool = False):
    """Menampilkan stiker animasi karakter lucu tanpa terpotong menjadi teks kode."""
    char_key = character.lower().strip()

    themes = {
        "naruto": {
            "name": "Naruto Uzumaki",
            "bg": "linear-gradient(135deg, #FF6B00 0%, #FF9E00 100%)",
            "border": "#1E3A8A",
            "badge": "#38BDF8",
            "text_color": "#FFFFFF",
            "svg": '<svg viewBox="0 0 120 120" width="70" height="70"><circle cx="60" cy="62" r="45" fill="#FFE0B2" stroke="#1E293B" stroke-width="3"/><polygon points="15,48 25,14 44,32 60,8 76,32 95,14 105,48 92,38 60,34 28,38" fill="#FFD60A" stroke="#1E293B" stroke-width="2.5"/><rect x="20" y="38" width="80" height="15" rx="5" fill="#1D4ED8" stroke="#1E293B" stroke-width="2.5"/><rect x="42" y="40" width="36" height="11" rx="3" fill="#CBD5E1" stroke="#475569" stroke-width="1.5"/><circle cx="44" cy="65" r="5" fill="#0284C7"/><circle cx="76" cy="65" r="5" fill="#0284C7"/><line x1="22" y1="68" x2="36" y2="70" stroke="#1E293B" stroke-width="2"/><line x1="22" y1="74" x2="36" y2="74" stroke="#1E293B" stroke-width="2"/><line x1="84" y1="70" x2="98" y2="68" stroke="#1E293B" stroke-width="2"/><line x1="84" y1="74" x2="98" y2="74" stroke="#1E293B" stroke-width="2"/><path d="M44,82 Q60,96 76,82 Z" fill="#FFFFFF" stroke="#1E293B" stroke-width="2.5"/></svg>'
        },
        "doraemon": {
            "name": "Doraemon",
            "bg": "linear-gradient(135deg, #0096C7 0%, #48CAE4 100%)",
            "border": "#E63946",
            "badge": "#FFD166",
            "text_color": "#FFFFFF",
            "svg": '<svg viewBox="0 0 120 120" width="70" height="70"><rect x="57" y="6" width="6" height="14" fill="#F59E0B" stroke="#1E293B" stroke-width="2"/><ellipse cx="60" cy="6" rx="22" ry="4" fill="#FBBF24" stroke="#1E293B" stroke-width="2"/><circle cx="60" cy="64" r="45" fill="#0096C7" stroke="#1E293B" stroke-width="3"/><circle cx="60" cy="70" r="37" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/><ellipse cx="50" cy="44" rx="9" ry="11" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/><ellipse cx="70" cy="44" rx="9" ry="11" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/><circle cx="52" cy="45" r="3.5" fill="#1E293B"/><circle cx="68" cy="45" r="3.5" fill="#1E293B"/><circle cx="60" cy="56" r="6" fill="#E63946" stroke="#1E293B" stroke-width="2"/><line x1="60" y1="62" x2="60" y2="82" stroke="#1E293B" stroke-width="2"/><path d="M36,75 Q60,98 84,75" fill="none" stroke="#1E293B" stroke-width="2.5"/><rect x="30" y="102" width="60" height="7" rx="3" fill="#E63946"/><circle cx="60" cy="107" r="7" fill="#FFD166" stroke="#1E293B" stroke-width="2"/></svg>'
        },
        "upin_ipin": {
            "name": "Upin & Ipin",
            "bg": "linear-gradient(135deg, #FFB703 0%, #3A86FF 100%)",
            "border": "#FFFFFF",
            "badge": "#A7F3D0",
            "text_color": "#0F172A",
            "svg": '<svg viewBox="0 0 140 120" width="82" height="70"><circle cx="44" cy="64" r="31" fill="#FDE68A" stroke="#1E293B" stroke-width="2.5"/><path d="M44,33 Q48,18 40,22" fill="none" stroke="#1E293B" stroke-width="3" stroke-linecap="round"/><circle cx="35" cy="60" r="4" fill="#1E293B"/><circle cx="53" cy="60" r="4" fill="#1E293B"/><path d="M35,73 Q44,83 53,73" fill="none" stroke="#1E293B" stroke-width="2.5"/><rect x="26" y="94" width="36" height="16" rx="6" fill="#FACC15" stroke="#1E293B" stroke-width="2"/><text x="44" y="106" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">U</text><circle cx="96" cy="64" r="31" fill="#FDE68A" stroke="#1E293B" stroke-width="2.5"/><circle cx="87" cy="60" r="4" fill="#1E293B"/><circle cx="105" cy="60" r="4" fill="#1E293B"/><path d="M87,73 Q96,83 105,73" fill="none" stroke="#1E293B" stroke-width="2.5"/><rect x="78" y="94" width="36" height="16" rx="6" fill="#38BDF8" stroke="#1E293B" stroke-width="2"/><text x="96" y="106" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">I</text></svg>'
        },
        "cicak_salto": {
            "name": "Geng Cicak Salto (Mei Mei • Ehsan • Fizi • Susanti)",
            "bg": "linear-gradient(135deg, #EC4899 0%, #8B5CF6 50%, #06B6D4 100%)",
            "border": "#FDE047",
            "badge": "#FEF08A",
            "text_color": "#FFFFFF",
            "svg": '<svg viewBox="0 0 120 120" width="70" height="70"><circle cx="60" cy="60" r="48" fill="#FEF08A" stroke="#1E293B" stroke-width="3"/><text x="60" y="54" font-size="28" text-anchor="middle">🦎✨</text><text x="60" y="84" font-size="12" font-weight="900" text-anchor="middle" fill="#1E293B">CICAK SALTO</text></svg>'
        }
    }

    t = themes.get(char_key, themes["cicak_salto"])
    pad = "10px 14px" if compact else "14px 18px"
    html_card = (
        f'<div style="background:{t["bg"]};border:3px solid {t["border"]};border-radius:18px;'
        f'padding:{pad};display:flex;align-items:center;gap:14px;box-shadow:0 8px 20px rgba(0,0,0,0.12);margin-bottom:12px;">'
        f'<div class="float-mascot" style="flex-shrink:0;">{t["svg"]}</div>'
        f'<div><span style="background:{t["badge"]};color:#0F172A;font-weight:800;font-size:0.74rem;'
        f'padding:3px 10px;border-radius:999px;text-transform:uppercase;letter-spacing:0.5px;">✨ {t["name"]}</span>'
        f'<p style="margin:6px 0 0 0;color:{t["text_color"]};font-weight:700;font-size:0.94rem;'
        f'line-height:1.35;text-shadow:0 1px 2px rgba(0,0,0,0.15);">“{quote}”</p></div></div>'
    )
    st.markdown(html_card, unsafe_allow_html=True)