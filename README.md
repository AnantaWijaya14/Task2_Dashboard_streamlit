# Dashboard Analisis Data Superstore

Dashboard interaktif yang dibangun menggunakan **Streamlit**, **Pandas**, dan **Plotly Express** untuk mengeksplorasi dan menganalisis metrik penjualan dari dataset Superstore. Aplikasi ini memudahkan pengguna untuk menemukan insight bisnis melalui visualisasi dinamis dan filter data berlapis.

**Live Demo Web:** [Superstore Dashboard - Ananta](https://superstoredashboard-ananta.streamlit.app/)

## Fitur Utama

* **Indikator Kinerja Utama (KPI):** Menampilkan metrik Total Sales, Total Profit, dan Jumlah Data secara real-time di bagian atas halaman. Angka ini akan otomatis menyesuaikan dengan filter yang sedang aktif.
* **Pemilihan Variabel Fleksibel:** Mendukung analisis terfokus pada salah satu dari empat metrik utama: Sales, Profit, Quantity, atau Discount.
* **Filter Interaktif (Sidebar):** Pengguna dapat menyaring data secara spesifik menggunakan multiselect untuk kolom Category (Furniture, Office Supplies, Technology) dan Region (South, West, Central, East).
* **Fitur Ringkasan Statistik Deskriptif:** Di bagian menu pengaturan (sidebar), terdapat tombol **"Tampilkan Statistik"**. Jika ditekan, dashboard akan memunculkan tabel tambahan di bagian bawah grafik yang menyajikan perhitungan statistik terperinci untuk variabel yang sedang dipilih. Metrik yang ditampilkan meliputi:
  * **count**: Jumlah total data
  * **mean**: Nilai rata-rata
  * **std**: Standar deviasi (penyebaran data)
  * **min**: Nilai terendah
  * **25%, 50%, 75%**: Nilai kuartil (Q1, Median/Q2, Q3)
  * **max**: Nilai tertinggi

## Pratinjau Visual & Jenis Grafik

Aplikasi ini menyediakan tiga jenis grafik dinamis yang dapat diubah sesuai kebutuhan analisis. 

### 1. Bar Chart (Grafik Batang)
Digunakan untuk membandingkan nilai total antar kategori produk. *(Contoh: Analisis jumlah Quantity pada kategori Furniture, Office Supplies, dan Technology).*

![Bar Chart](barchart.jpg)

### 2. Line Chart (Grafik Garis)
Digunakan untuk melihat tren pergerakan data dari waktu ke waktu yang dikelompokkan pada akhir bulan (Month-End). *(Contoh: Fluktuasi Profit bulanan).*

![Line Chart](linechart.jpg)

### 3. Scatter Plot (Diagram Pencar)
Digunakan untuk memetakan korelasi antara Sales (Sumbu X) dan Profit/Quantity (Sumbu Y). Titik-titik data dibedakan warnanya berdasarkan Kategori produk, dan dilengkapi dengan tooltip hover interaktif.

![Scatter Plot](scatterplot.jpg)

## Struktur Direktori

Untuk menjalankan dashboard secara lokal, pastikan file berikut berada dalam satu folder yang sama:
* `dashboard.py` (File utama berisi kode aplikasi Streamlit)
* `superstore.csv` (Dataset dengan format encoding `windows-1252`)
* `requirements.txt` (Daftar library pendukung)

## Prasyarat & Cara Instalasi (Lokal)

Aplikasi ini membutuhkan beberapa pustaka Python. Jika ingin menjalankannya di komputer lokal, pastikan Anda sudah menginstal daftar pustaka di `requirements.txt`:

```text
streamlit
pandas
plotly
```

**Langkah-langkah menjalankan aplikasi:**
1. Buka terminal atau command prompt di komputer Anda.
2. Navigasikan ke direktori tempat file `dashboard.py` dan dataset disimpan.
3. Instal library yang dibutuhkan dengan perintah: `pip install -r requirements.txt`
4. Jalankan perintah eksekusi Streamlit berikut:
   ```bash
   streamlit run dashboard.py
   ```
5. Aplikasi akan secara otomatis terbuka di tab baru pada browser bawaan Anda.
