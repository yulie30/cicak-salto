#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modul Utilitas: Auto-Update Data BPS Tahunan, WebAPI BPS & Stiker Karakter Animasi
"""
import os
import re
import base64
import requests
import pandas as pd
import streamlit as st

# File dataset lokal utama
FILE_TPT = "bps_tpt_kelompok_umur.csv"
FILE_P0 = "bps_kemiskinan_p0_provinsi.csv"
FILE_GINI = "bps_gini_ratio_provinsi.csv"


def _default_fallback_data():
    """Dataset bawaan multi-tahun (2022–2025) jika file CSV lokal belum tersedia."""
    df_tpt = pd.DataFrame({
        "Kelompok_Umur": [
            "15-19", "20-24", "25-29", "30-34", "35-39",
            "40-44", "45-49", "50-54", "55-59", "60+"
        ],
        "2022_Agustus": [29.08, 17.02, 7.21, 3.74, 2.55, 2.18, 2.04, 1.96, 1.85, 2.85],
        "2023_Agustus": [25.77, 16.85, 6.95, 3.52, 2.38, 2.05, 1.91, 1.82, 1.74, 1.28],
        "2024_Agustus": [24.25, 15.34, 6.48, 3.29, 2.21, 1.92, 1.79, 1.68, 1.61, 1.15],
        "2025_Agustus": [23.40, 14.85, 6.20, 3.15, 2.12, 1.84, 1.72, 1.60, 1.54, 1.10]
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
        "Total_2024":     [14.23, 8.15, 5.97, 6.67, 7.10, 10.97, 13.56, 10.69, 4.30, 7.46, 10.47, 10.83, 9.79, 5.84, 4.00, 12.91, 19.48, 6.32, 8.06, 17.26],
        "Perkotaan_2025": [9.12, 7.35, 4.55, 5.20, 8.50, 9.80, 12.65, 7.88, 4.15, 6.89, 9.10, 9.95, 7.28, 5.22, 3.48, 12.30, 8.32, 4.25, 4.42, 4.60],
        "Perdesaan_2025": [16.15, 8.82, 6.85, 7.54, 6.18, 11.60, 13.75, 11.95, 0.00, 9.42, 11.45, 12.35, 12.90, 7.30, 4.88, 12.65, 22.60, 7.60, 10.75, 25.90],
        "Total_2025":     [13.70, 7.85, 5.72, 6.38, 6.82, 10.55, 13.10, 10.25, 4.15, 7.18, 9.98, 10.48, 9.38, 5.58, 3.82, 12.38, 18.75, 6.05, 7.72, 16.55]
    })

    df_gini = pd.DataFrame({
        "Provinsi": provinsi_list,
        "Perkotaan_2024": [0.328, 0.326, 0.312, 0.335, 0.348, 0.354, 0.365, 0.334, 0.423, 0.428, 0.391, 0.445, 0.388, 0.368, 0.369, 0.382, 0.324, 0.338, 0.395, 0.315],
        "Perdesaan_2024": [0.271, 0.258, 0.254, 0.281, 0.289, 0.298, 0.295, 0.286, 0.000, 0.318, 0.315, 0.342, 0.312, 0.294, 0.311, 0.329, 0.298, 0.284, 0.338, 0.412],
        "Total_2024":     [0.294, 0.297, 0.287, 0.306, 0.315, 0.331, 0.328, 0.303, 0.423, 0.412, 0.364, 0.435, 0.365, 0.359, 0.356, 0.361, 0.316, 0.311, 0.377, 0.396],
        "Perkotaan_2025": [0.322, 0.321, 0.308, 0.330, 0.342, 0.349, 0.358, 0.329, 0.418, 0.421, 0.385, 0.438, 0.382, 0.362, 0.363, 0.376, 0.319, 0.332, 0.389, 0.310],
        "Perdesaan_2025": [0.266, 0.254, 0.250, 0.276, 0.284, 0.293, 0.290, 0.281, 0.000, 0.312, 0.310, 0.336, 0.307, 0.289, 0.306, 0.323, 0.292, 0.279, 0.332, 0.405],
        "Total_2025":     [0.289, 0.292, 0.282, 0.301, 0.310, 0.326, 0.322, 0.298, 0.418, 0.406, 0.358, 0.429, 0.359, 0.353, 0.350, 0.355, 0.311, 0.306, 0.371, 0.389]
    })
    return df_tpt, df_p0, df_gini


@st.cache_data(ttl=86400)  # Otomatis refresh cache setiap 24 jam
def get_default_datasets():
    """Memuat dataset dari file CSV lokal jika ada, atau fallback bawaan."""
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
    """
    Mendeteksi tahun-tahun yang tersedia pada kolom DataFrame secara otomatis.
    Contoh: ['2022', '2023', '2024', '2025', ...] terurut dari terlama ke terbaru.
    """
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
    target_map = {
        "TPT": FILE_TPT,
        "P0": FILE_P0,
        "GINI": FILE_GINI
    }
    filename = target_map[jenis]
    df_new.to_csv(filename, index=False)
    st.cache_data.clear()
    return filename


def fetch_bps_webapi(api_key: str, domain: str = "0000", var_id: str = "543", tahun_id: str = ""):
    """
    Menarik data terbaru langsung dari WebAPI Resmi BPS (https://webapi.bps.go.id).
    Membutuhkan API Key terdaftar dari webapi.bps.go.id.
    """
    base_url = f"https://webapi.bps.go.id/v1/api/list/model/data/lang/ind/domain/{domain}/var/{var_id}"
    if tahun_id:
        base_url += f"/th/{tahun_id}"
    base_url += f"/key/{api_key.strip()}"

    headers = {"User-Agent": "Mozilla/5.0 (BigData-Student-Dashboard/1.0)"}
    resp = requests.get(base_url, headers=headers, timeout=20)
    resp.raise_for_status()
    return resp.json()


def get_image_base64(path: str):
    """Konversi gambar lokal ke base64 untuk disematkan ke komponen HTML."""
    if os.path.exists(path):
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return None


def render_character_sticker(character: str, quote: str, compact: bool = False):
    """
    Menampilkan kartu stiker animasi karakter lucu (Naruto, Doraemon, Upin & Ipin).
    Jika file PNG/GIF tersedia di folder assets/stickers/, akan otomatis dipakai;
    jika belum ada, menampilkan ilustrasi vektor warna-warni bawaan anti-error!
    """
    char_key = character.lower().strip()

    themes = {
        "naruto": {
            "name": "Naruto Uzumaki",
            "bg": "linear-gradient(135deg, #FF6B00 0%, #FF9E00 100%)",
            "border": "#023E8A",
            "badge": "#00B4D8",
            "text_color": "#FFFFFF",
            "local_img": "assets/stickers/naruto.png",
            "svg": """
            <svg viewBox="0 0 120 120" width="76" height="76">
              <circle cx="60" cy="62" r="46" fill="#FFE0B2" stroke="#1E293B" stroke-width="3"/>
              <!-- Rambut Kuning Landak -->
              <polygon points="15,48 25,14 44,32 60,8 76,32 95,14 105,48 92,38 60,34 28,38" fill="#FFD60A" stroke="#1E293B" stroke-width="2.5"/>
              <!-- Ikat Kepala Konoha -->
              <rect x="20" y="38" width="80" height="15" rx="5" fill="#1D4ED8" stroke="#1E293B" stroke-width="2.5"/>
              <rect x="42" y="40" width="36" height="11" rx="3" fill="#CBD5E1" stroke="#475569" stroke-width="1.5"/>
              <path d="M55,45 Q60,41 64,45 Q60,49 57,46" fill="none" stroke="#1E293B" stroke-width="2"/>
              <!-- Mata & Kumis Kucing -->
              <circle cx="44" cy="65" r="5" fill="#0284C7"/>
              <circle cx="76" cy="65" r="5" fill="#0284C7"/>
              <line x1="22" y1="68" x2="36" y2="70" stroke="#1E293B" stroke-width="2"/>
              <line x1="22" y1="74" x2="36" y2="74" stroke="#1E293B" stroke-width="2"/>
              <line x1="84" y1="70" x2="98" y2="68" stroke="#1E293B" stroke-width="2"/>
              <line x1="84" y1="74" x2="98" y2="74" stroke="#1E293B" stroke-width="2"/>
              <!-- Senyum Lebar -->
              <path d="M44,82 Q60,96 76,82 Z" fill="#FFFFFF" stroke="#1E293B" stroke-width="2.5"/>
            </svg>
            """
        },
        "doraemon": {
            "name": "Doraemon",
            "bg": "linear-gradient(135deg, #0096C7 0%, #48CAE4 100%)",
            "border": "#E63946",
            "badge": "#FFD166",
            "text_color": "#FFFFFF",
            "local_img": "assets/stickers/doraemon.png",
            "svg": """
            <svg viewBox="0 0 120 120" width="76" height="76">
              <!-- Baling-baling Bambu -->
              <rect x="57" y="6" width="6" height="14" fill="#F59E0B" stroke="#1E293B" stroke-width="2"/>
              <ellipse cx="60" cy="6" rx="22" ry="4" fill="#FBBF24" stroke="#1E293B" stroke-width="2"/>
              <!-- Kepala Biru -->
              <circle cx="60" cy="64" r="46" fill="#0096C7" stroke="#1E293B" stroke-width="3"/>
              <circle cx="60" cy="70" r="38" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/>
              <!-- Mata -->
              <ellipse cx="50" cy="44" rx="9" ry="11" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/>
              <ellipse cx="70" cy="44" rx="9" ry="11" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/>
              <circle cx="52" cy="45" r="3.5" fill="#1E293B"/>
              <circle cx="68" cy="45" r="3.5" fill="#1E293B"/>
              <!-- Hidung Merah -->
              <circle cx="60" cy="56" r="6" fill="#E63946" stroke="#1E293B" stroke-width="2"/>
              <!-- Kumis & Senyum -->
              <line x1="60" y1="62" x2="60" y2="82" stroke="#1E293B" stroke-width="2"/>
              <path d="M36,75 Q60,98 84,75" fill="none" stroke="#1E293B" stroke-width="2.5"/>
              <line x1="25" y1="62" x2="44" y2="66" stroke="#1E293B" stroke-width="2"/>
              <line x1="25" y1="70" x2="44" y2="70" stroke="#1E293B" stroke-width="2"/>
              <line x1="76" y1="66" x2="95" y2="62" stroke="#1E293B" stroke-width="2"/>
              <line x1="76" y1="70" x2="95" y2="70" stroke="#1E293B" stroke-width="2"/>
              <!-- Kalung & Lonceng -->
              <rect x="30" y="102" width="60" height="7" rx="3" fill="#E63946"/>
              <circle cx="60" cy="107" r="7" fill="#FFD166" stroke="#1E293B" stroke-width="2"/>
            </svg>
            """
        },
        "upin_ipin": {
            "name": "Upin & Ipin",
            "bg": "linear-gradient(135deg, #FFB703 0%, #3A86FF 100%)",
            "border": "#FFFFFF",
            "badge": "#10B981",
            "text_color": "#0F172A",
            "local_img": "assets/stickers/upin_ipin.png",
            "svg": """
            <svg viewBox="0 0 140 120" width="88" height="76">
              <!-- Upin (Kiri - Kuning) -->
              <circle cx="44" cy="64" r="32" fill="#FDE68A" stroke="#1E293B" stroke-width="2.5"/>
              <path d="M44,32 Q48,18 40,22" fill="none" stroke="#1E293B" stroke-width="3" stroke-linecap="round"/>
              <circle cx="35" cy="60" r="4" fill="#1E293B"/>
              <circle cx="53" cy="60" r="4" fill="#1E293B"/>
              <path d="M35,73 Q44,83 53,73" fill="none" stroke="#1E293B" stroke-width="2.5"/>
              <rect x="26" y="94" width="36" height="16" rx="6" fill="#FACC15" stroke="#1E293B" stroke-width="2"/>
              <text x="44" y="106" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">U</text>
              <!-- Ipin (Kanan - Biru) -->
              <circle cx="96" cy="64" r="32" fill="#FDE68A" stroke="#1E293B" stroke-width="2.5"/>
              <circle cx="87" cy="60" r="4" fill="#1E293B"/>
              <circle cx="105" cy="60" r="4" fill="#1E293B"/>
              <path d="M87,73 Q96,83 105,73" fill="none" stroke="#1E293B" stroke-width="2.5"/>
              <rect x="78" y="94" width="36" height="16" rx="6" fill="#38BDF8" stroke="#1E293B" stroke-width="2"/>
              <text x="96" y="106" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">I</text>
            </svg>
            """
        }
    }

    t = themes.get(char_key, themes["naruto"])
    b64 = get_image_base64(t["local_img"])
    if b64:
        avatar_html = f'<img src="data:image/png;base64,{b64}" style="width:74px;height:74px;object-fit:contain;border-radius:12px;"/>'
    else:
        avatar_html = t["svg"]

    pad = "10px 14px" if compact else "14px 18px"
    st.markdown(f"""
    <div class="anime-sticker-card" style="
        background: {t['bg']};
        border: 3px solid {t['border']};
        border-radius: 18px;
        padding: {pad};
        display: flex;
        align-items: center;
        gap: 14px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.12);
        margin-bottom: 12px;
    ">
        <div class="float-mascot" style="flex-shrink:0;">
            {avatar_html}
        </div>
        <div>
            <span style="
                background: {t['badge']};
                color: #0F172A;
                font-weight: 800;
                font-size: 0.75rem;
                padding: 3px 10px;
                border-radius: 999px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            ">✨ {t['name']}</span>
            <p style="
                margin: 6px 0 0 0;
                color: {t['text_color']};
                font-weight: 700;
                font-size: 0.95rem;
                line-height: 1.35;
                text-shadow: 0 1px 2px rgba(0,0,0,0.15);
            ">“{quote}”</p>
        </div>
    </div>
    """, unsafe_allow_html=True)