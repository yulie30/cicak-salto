# simulasi-kelompok
Materi simulasi kerja kelompok

kami kelompok 1 dengan anggota:
1. [Yuliyanti 021002405012](https://github.com/yulie30)
2. [Muhamad Ari Fahriyansyah 021002405013](https://github.com/arimulki0-cmd)
3. [Mohammad Alfa Reza 021002405021](https://github.com/streamlitg-cmd)
4. [Diska Yolanda 021002405023](https://github.com/diskayolanda22-source)

link streamlit kelompok kami bisa dilihat di [cicak salto](https://cicak-salto-01.streamlit.app/)
# 🦎 Simulasi Kerja Kelompok — Kelompok Cicak Salto (Kelompok 1)

[![Streamlit App](https://img.shields.io/badge/🚀_Buka_Dashboard_Streamlit-Cicak_Salto-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://cicak-salto-01.streamlit.app/)
![Mata Kuliah](https://img.shields.io/badge/Mata_Kuliah-Praktikum_Big_Data_(ELA6105)-0284C7?style=for-the-badge)
![Sumber Data](https://img.shields.io/badge/Sumber_Data-BPS_Indonesia-16A34A?style=for-the-badge)

Materi simulasi kerja kelompok **Praktikum Big Data (ELA6105)** — Eksplorasi Interaktif Indikator Sosial-Ekonomi Indonesia berdasarkan publikasi resmi **Badan Pusat Statistik (BPS)**.

🔗 **Link Aplikasi Streamlit Kelompok Kami:** 👉 **[Klik di Sini untuk Membuka Dashboard Cicak Salto](https://cicak-salto-01.streamlit.app/)**

---

## 👥 Profil Anggota Kelompok Cicak Salto

| No | Foto PP | Nama Lengkap & GitHub | NIM | Karakter & Peran | Instagram (IG) | Cita-Cita |
| :---: | :---: | :--- | :---: | :--- | :---: | :--- |
| **1** | <img src="assets/foto_yuliyanti.jpeg" width="80" height="80" alt="Yuliyanti"/> | **[Yuliyanti](https://github.com/yulie30)** | `021002405012` | 👓 **Mei Mei**<br>Visualisasi & Analisis (`page3.py`) | [@yuliyanti](https://instagram.com/) | Ekonom & Data Analyst Profesional |
| **2** | <img src="assets/foto_ari.jpeg" width="80" height="80" alt="Muhamad Ari Fahriyansyah"/> | **[Muhamad Ari Fahriyansyah](https://github.com/arimulki0-cmd)** | `021002405013` | 🎀 **Ehsan**<br>Arsitektur Utama & Profil (`app.py`, `page4.py`) | [@arifahriyansyah](https://instagram.com/) | Ekonom Kebijakan Publik & Data Scientist |
| **3** | <img src="assets/foto_alfa.jpeg" width="80" height="80" alt="Mohammad Alfa Reza"/> | **[Mohammad Alfa Reza](https://github.com/streamlitg-cmd)** | `021002405021` | ⚡ **Fizi**<br>Manajemen Dataset & API (`page2.py`) | [@alfareza](https://instagram.com/) | Analis Keuangan & Konsultan Ekonomi |
| **4** | <img src="assets/foto_diska.jpeg" width="80" height="80" alt="Diska Yolanda"/> | **[Diska Yolanda](https://github.com/diskayolanda22-source)** | `021002405023` | 🌸 **Susanti**<br>Beranda, Video Intro & KPI (`page1.py`) | [@diskayolanda](https://instagram.com/) | Ekonom Pembangunan & Perencana Strategis |

> *Catatan: Ganti tautan `@username` pada kolom Instagram sesuai akun IG masing-masing anggota jika diperlukan.*

---

## 📚 Pengertian & Definisi Variabel Statistik (BPS)

Dashboard ini menganalisis tiga indikator makro sosial-ekonomi utama yang bersumber dari **Badan Pusat Statistik (BPS) Republik Indonesia**:

### 1. 👷 Tingkat Pengangguran Terbuka (TPT)
* **Pengertian:** Persentase jumlah pengangguran terhadap jumlah angkatan kerja pada kelompok usia kerja (15 tahun ke atas). Penduduk yang termasuk kategori pengangguran terbuka meliputi mereka yang tak punya pekerjaan dan mencari pekerjaan, mempersiapkan usaha, tidak mencari pekerjaan karena merasa tidak mungkin mendapatkan pekerjaan, serta sudah punya pekerjaan tetapi belum mulai bekerja.
* **Rumus Perhitungan:**
  $$\text{TPT} = \left( \frac{\text{Jumlah Penganggur Terbuka}}{\text{Jumlah Angkatan Kerja}} \right) \times 100\%$$
* **Cakupan di Dashboard:** Dianalisis berdasarkan **Kelompok Umur** (`15–19` tahun hingga `60+` tahun) untuk melihat tingginya konsentrasi pengangguran usia muda (*youth unemployment*).
* **Sumber Survei:** Survei Angkatan Kerja Nasional (**Sakernas**), BPS RI.

### 2. 📉 Persentase Penduduk Miskin ($P_0$ / *Headcount Index*)
* **Pengertian:** Ukuran kemiskinan yang menunjukkan persentase penduduk yang memiliki rata-rata pengeluaran per kapita per bulan di bawah **Garis Kemiskinan (GK)**, yaitu batas minimum kebutuhan makanan (setara 2.100 kilokalori per kapita per hari) dan kebutuhan non-makanan esensial (perumahan, sandang, pendidikan, dan kesehatan).
* **Interpretasi:** Semakin tinggi nilai $P_0$, semakin besar proporsi penduduk miskin di suatu wilayah.
* **Cakupan di Dashboard:** Perbandingan antarprovinsi di Indonesia berdasarkan klasifikasi wilayah **Perkotaan**, **Perdesaan**, dan **Total**.
* **Sumber Survei:** Survei Sosial Ekonomi Nasional (**Susenas**), BPS RI.

### 3. ⚖️ Gini Ratio (Rasio Gini)
* **Pengertian:** Indikator statistik yang digunakan untuk mengukur derajat ketidakmerataan (ketimpangan) distribusi pengeluaran atau pendapatan penduduk di suatu wilayah secara menyeluruh.
* **Rentang Nilai & Interpretasi:** Nilai Gini Ratio berkisar antara **$0$ sampai dengan $1$**:
  * **$0$:** Pemerataan sempurna (seluruh penduduk memiliki tingkat pengeluaran yang sama persis).
  * **$< 0,3$:** Tingkat ketimpangan rendah.
  * **$0,3 - 0,5$:** Tingkat ketimpangan sedang.
  * **$> 0,5$:** Tingkat ketimpangan tinggi ($1$ = ketimpangan sempurna).
* **Cakupan di Dashboard:** Pemeringkatan ketimpangan antarprovinsi serta analisis kuadran hubungan antara kemiskinan ($P_0$) dan ketimpangan (Gini Ratio).
* **Sumber Survei:** Survei Sosial Ekonomi Nasional (**Susenas**), BPS RI.

---

## 🗂️ Fitur Utama Aplikasi Streamlit

1. **🏠 Beranda & Video Intro (`page1.py`):** Menampilkan video animasi pembuka karakter Kelompok Cicak Salto serta kartu indikator makro (KPI) BPS yang ter-update otomatis mengikuti tahun terbaru.
2. **📊 Dataset, Sumber & Update BPS (`page2.py`):** Eksplorasi tabel mentah TPT, Kemiskinan ($P_0$), dan Gini Ratio, fitur pembaruan data tahunan (*Upload CSV/Excel* & *WebAPI BPS*), serta dokumentasi foto *step-by-step* pengambilan data.
3. **📈 Visualisasi & Analisis (`page3.py`):** Grafik interaktif Plotly untuk tren pengangguran usia muda, disparitas kemiskinan kota vs desa, peringkat Gini Ratio, dan pemetaan kuadran korelasi $P_0$ vs Gini Ratio.
4. **👥 Profil Kelompok Cicak Salto (`page4.py`):** Kartu profil lengkap anggota tim beserta foto dan pembagian tugas proyek.
5.
