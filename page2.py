#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Halaman 2: Manajemen Dataset BPS, Sumber Data, Foto Step-by-Step & Auto-Update Tahunan
"""
import os
import streamlit as st
import pandas as pd
from utils_bps import (
    get_default_datasets,
    detect_years,
    save_updated_dataset,
    fetch_bps_webapi,
    render_character_sticker
)

st.title("📊 Dataset Statistik BPS, Sumber & Metodologi Data")
st.caption("Pengelolaan data terintegrasi otomatis setiap tahun, dokumentasi sumber resmi BPS, serta langkah & foto pengambilan data.")

render_character_sticker(
    "doraemon",
    "Semua sumber data resmi BPS, foto langkah pengambilan data, dan tombol update tahunan ada di sini!",
    compact=True
)

df_tpt, df_p0, df_gini = get_default_datasets()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1️⃣ TPT Kelompok Umur",
    "2️⃣ Kemiskinan (P0)",
    "3️⃣ Gini Ratio",
    "🔄 Update Data BPS Tahunan",
    "📸 Sumber & Foto Step-by-Step"
])

# --- TAB 1: TPT KELOMPOK UMUR ---
with tab1:
    st.subheader("Tabel Tingkat Pengangguran Terbuka (TPT) Menurut Kelompok Umur (%)")
    years_tpt = detect_years(df_tpt)
    latest_tpt = years_tpt[-1] if years_tpt else "2025"
    col_latest_tpt = f"{latest_tpt}_Agustus"

    col_a, col_b = st.columns([3, 1])
    with col_a:
        st.dataframe(df_tpt, use_container_width=True, hide_index=True)
    with col_b:
        st.markdown(f"**Statistik Ringkas ({latest_tpt}):**")
        if col_latest_tpt in df_tpt.columns:
            st.metric("Tertinggi (15-19 Thn)", f"{df_tpt[col_latest_tpt].max():.2f}%")
            st.metric("Terendah (60+ Thn)", f"{df_tpt[col_latest_tpt].min():.2f}%")
        st.download_button(
            "⬇️ Unduh CSV TPT",
            df_tpt.to_csv(index=False).encode("utf-8"),
            "bps_tpt_kelompok_umur.csv",
            "text/csv",
            use_container_width=True
        )

# --- TAB 2: KEMISKINAN P0 ---
with tab2:
    st.subheader("Tabel Persentase Penduduk Miskin (P0) Menurut Provinsi & Daerah (%)")
    prov_filter_p0 = st.multiselect(
        "Filter Provinsi (Kosongkan untuk menampilkan semua):",
        options=df_p0["Provinsi"].tolist(),
        key="filter_p0"
    )
    df_p0_view = df_p0[df_p0["Provinsi"].isin(prov_filter_p0)] if prov_filter_p0 else df_p0
    st.dataframe(df_p0_view, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Unduh CSV Kemiskinan (P0)",
        df_p0_view.to_csv(index=False).encode("utf-8"),
        "bps_kemiskinan_p0_provinsi.csv",
        "text/csv"
    )

# --- TAB 3: GINI RATIO ---
with tab3:
    st.subheader("Tabel Gini Ratio Menurut Provinsi & Daerah")
    prov_filter_gini = st.multiselect(
        "Filter Provinsi (Kosongkan untuk menampilkan semua):",
        options=df_gini["Provinsi"].tolist(),
        key="filter_gini"
    )
    df_gini_view = df_gini[df_gini["Provinsi"].isin(prov_filter_gini)] if prov_filter_gini else df_gini
    st.dataframe(df_gini_view, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Unduh CSV Gini Ratio",
        df_gini_view.to_csv(index=False).encode("utf-8"),
        "bps_gini_ratio_provinsi.csv",
        "text/csv"
    )

# --- TAB 4: FITUR AUTO-UPDATE DATA BPS SETIAP TAHUN ---
with tab4:
    st.subheader("🔄 Sistem Pembaruan Data BPS Tahunan (Otomatis & Real-Time)")
    st.info(
        "Dashboard ini dirancang dengan **Deteksi Tahun Dinamis**. Setiap kali data BPS tahun terbaru "
        "(misalnya 2026, 2027, dst.) ditambahkan di bawah ini, seluruh grafik di Halaman 3 dan ringkasan di Halaman 1 "
        "akan **otomatis menampilkan tahun terbaru** tanpa perlu mengubah kode program!"
    )

    col_up1, col_up2 = st.columns(2)
    with col_up1:
        with st.container(border=True):
            st.markdown("#### 📤 Metode 1: Upload File CSV/Excel Rilis Tahunan BPS")
            st.caption("Unggah file terbaru dari portal BPS untuk menggabungkan (merge) atau memperbarui dataset utama.")
            target_ds = st.selectbox(
                "Pilih Dataset yang Akan Di-update:",
                options=["TPT", "P0", "GINI"],
                format_func=lambda x: {
                    "TPT": "1. TPT Menurut Kelompok Umur",
                    "P0": "2. Persentase Penduduk Miskin (P0)",
                    "GINI": "3. Gini Ratio Provinsi"
                }[x]
            )
            mode_update = st.radio(
                "Mode Pembaruan:",
                ["Gabungkan Kolom Tahun Baru (Merge)", "Ganti Seluruh Tabel (Replace)"],
                horizontal=True
            )
            file_baru = st.file_uploader("Unggah CSV / Excel BPS Terbaru", type=["csv", "xlsx"], key="annual_updater")

            if file_baru is not None:
                try:
                    df_new = pd.read_csv(file_baru) if file_baru.name.endswith(".csv") else pd.read_excel(file_baru)
                    st.write("**Pratinjau Data Baru:**")
                    st.dataframe(df_new.head(5), use_container_width=True)

                    if st.button("💾 Simpan & Terapkan Update Tahun Terbaru", type="primary", use_container_width=True):
                        if mode_update.startswith("Gabungkan"):
                            base_df = {"TPT": df_tpt, "P0": df_p0, "GINI": df_gini}[target_ds]
                            key_col = "Kelompok_Umur" if target_ds == "TPT" else "Provinsi"
                            if key_col in df_new.columns and key_col in base_df.columns:
                                cols_to_add = [c for c in df_new.columns if c != key_col and c not in base_df.columns]
                                df_final = pd.merge(base_df, df_new[[key_col] + cols_to_add], on=key_col, how="left")
                            else:
                                df_final = df_new
                        else:
                            df_final = df_new

                        saved_path = save_updated_dataset(target_ds, df_final)
                        st.success(f"✅ Berhasil memperbarui **{saved_path}**! Silakan cek grafik terbaru di menu Visualisasi.")
                        st.balloons()
                except Exception as e:
                    st.error(f"Gagal memproses file: {e}")

    with col_up2:
        with st.container(border=True):
            st.markdown("#### 🌐 Metode 2: Sinkronisasi Langsung via WebAPI BPS")
            st.caption("Tarik data langsung dari server resmi `webapi.bps.go.id` menggunakan API Key.")
            bps_key = st.text_input("Masukkan BPS WebAPI Key:", type="password", placeholder="Contoh: dec6ad5937bd46f1...")
            col_api1, col_api2 = st.columns(2)
            with col_api1:
                domain_bps = st.text_input("Kode Domain Wilayah:", value="0000", help="0000 = Nasional Indonesia")
            with col_api2:
                var_bps = st.text_input("ID Variabel BPS:", value="543", help="ID variabel tabel dinamis BPS")

            if st.button("🔄 Tarik Data dari API BPS Sekarang", use_container_width=True):
                if not bps_key:
                    st.warning("⚠️ Silakan masukkan API Key BPS terlebih dahulu (daftar gratis di webapi.bps.go.id).")
                else:
                    try:
                        with st.spinner("Menghubungi server resmi BPS..."):
                            hasil_json = fetch_bps_webapi(bps_key, domain=domain_bps, var_id=var_bps)
                        st.success("✅ Koneksi WebAPI BPS berhasil!")
                        st.json(hasil_json)
                    except Exception as e:
                        st.error(f"Gagal mengambil data API BPS: {e}")

            st.markdown("---")
            if st.button("♻️ Refresh Cache Data Tahunan Sekarang", use_container_width=True):
                st.cache_data.clear()
                st.success("✅ Cache berhasil disegarkan! Data terbaru siap ditampilkan.")

# --- TAB 5: SUMBER DATA, CARA PENGAMBILAN DATA & FOTO STEP-BY-STEP ---
with tab5:
    st.subheader("📚 1. Sumber Data Resmi Badan Pusat Statistik (BPS)")
    df_sumber = pd.DataFrame([
        {
            "No": 1,
            "Nama Dataset": "Tingkat Pengangguran Terbuka (TPT) Menurut Kelompok Umur",
            "Sumber Survei BPS": "Survei Angkatan Kerja Nasional (Sakernas) - Periode Agustus",
            "Instansi Penerbit": "Badan Pusat Statistik (BPS) RI",
            "Tautan Resmi": "https://www.bps.go.id (Subjek: Tenaga Kerja)"
        },
        {
            "No": 2,
            "Nama Dataset": "Persentase Penduduk Miskin (P0) Menurut Provinsi dan Daerah",
            "Sumber Survei BPS": "Survei Sosial Ekonomi Nasional (Susenas)",
            "Instansi Penerbit": "Badan Pusat Statistik (BPS) RI",
            "Tautan Resmi": "https://www.bps.go.id (Subjek: Kemiskinan & Ketimpangan)"
        },
        {
            "No": 3,
            "Nama Dataset": "Gini Ratio Menurut Provinsi dan Daerah",
            "Sumber Survei BPS": "Survei Sosial Ekonomi Nasional (Susenas)",
            "Instansi Penerbit": "Badan Pusat Statistik (BPS) RI",
            "Tautan Resmi": "https://www.bps.go.id (Subjek: Kemiskinan & Ketimpangan)"
        }
    ])
    st.dataframe(df_sumber, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("🧭 2. Cara Pengambilan Data dari Portal BPS")
    st.markdown("""
    1. **Langkah 1 — Mengakses Portal Resmi BPS:** Buka laman resmi Badan Pusat Statistik di [https://www.bps.go.id](https://www.bps.go.id) melalui browser.
    2. **Langkah 2 — Memilih Kategori & Subjek Statistik:** Masuk ke menu **Statistik** → pilih subjek **Tenaga Kerja** (untuk data TPT Kelompok Umur) serta subjek **Kemiskinan dan Ketimpangan** (untuk data Persentase Penduduk Miskin P0 dan Gini Ratio).
    3. **Langkah 3 — Mengatur Filter Tahun & Wilayah Provinsi:** Pada tabel dinamis BPS, pilih cakupan **Seluruh Provinsi (34/38 Provinsi)**, klasifikasi wilayah (**Perkotaan, Perdesaan, Total**), serta rentang tahun survei (**2022–2025+**).
    4. **Langkah 4 — Mengunduh Dataset Mentah (.xlsx / .csv):** Klik tombol **Download / Export** pada tabel BPS untuk menyimpan data mentah dalam format Excel (`.xlsx`) atau CSV (`.csv`).
    5. **Langkah 5 — Data Cleaning & Integrasi ke Python / Streamlit:** Membersihkan baris header kosong, menyeragamkan nama kolom tahun (`2024_Agustus`, `Total_2025`, dll.) menggunakan `pandas` di JupyterLab, lalu menyimpannya sebagai file `.csv` siap pakai di Streamlit.
    """)

    st.markdown("---")
    st.subheader("📸 3. Dokumentasi Foto Step-by-Step Pengambilan Data")
    st.caption("Simpan tangkapan layar (*screenshot*) di folder `assets/` dengan nama `step1_bps.png` s.d. `step5_bps.png`, atau unggah langsung di bawah ini:")

    steps_info = [
        ("Step 1: Membuka Portal Resmi BPS (bps.go.id)", "assets/step1_bps.png", "Tampilan halaman utama website Badan Pusat Statistik (BPS) Indonesia."),
        ("Step 2: Memilih Subjek Tenaga Kerja & Kemiskinan", "assets/step2_bps.png", "Navigasi menu Statistik menuju subjek Sakernas (TPT) dan Susenas (P0 & Gini Ratio)."),
        ("Step 3: Filter Tahun & Wilayah Provinsi", "assets/step3_bps.png", "Pemilihan variabel kelompok umur, provinsi, perkotaan/perdesaan, serta tahun publikasi."),
        ("Step 4: Mengunduh Dataset (.xlsx / .csv)", "assets/step4_bps.png", "Proses ekspor/download tabel statistik resmi dari website BPS."),
        ("Step 5: Data Cleaning & Integrasi JupyterLab", "assets/step5_bps.png", "Proses pembersihan data menggunakan Python Pandas di JupyterLab sebelum masuk Streamlit.")
    ]

    for idx, (judul, img_path, deskripsi) in enumerate(steps_info, start=1):
        with st.container(border=True):
            c_txt, c_img = st.columns([1.2, 1.8])
            with c_txt:
                st.markdown(f"#### 🖼️ {judul}")
                st.write(deskripsi)
                up_step = st.file_uploader(
                    f"Unggah Foto {judul} (Opsional)",
                    type=["png", "jpg", "jpeg"],
                    key=f"upload_step_{idx}"
                )
            with c_img:
                alt_jpg = img_path.replace(".png", ".jpg")
                if up_step is not None:
                    st.image(up_step, caption=judul, use_container_width=True)
                elif os.path.exists(img_path):
                    st.image(img_path, caption=judul, use_container_width=True)
                elif os.path.exists(alt_jpg):
                    st.image(alt_jpg, caption=judul, use_container_width=True)
                else:
                    st.warning(f"📂 Belum ada file `{img_path}`. Silakan simpan screenshot ke folder `assets/` atau unggah melalui tombol di samping.")