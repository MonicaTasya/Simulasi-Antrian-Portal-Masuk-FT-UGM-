# Simulasi Sistem Portal Masuk Otomatis FT UGM - Aspek Stokastik

Aplikasi simulasi berbasis agen (_Agent-Based Modeling_) dan _event-driven_ menggunakan pustaka **Pygame** untuk memodelkan antrean kendaraan pada gerbang masuk otomatis Fakultas Teknik Universitas Gadjah Mada (FT UGM).

---

## Fitur Utama

- **Multi-Lane Simulation**: Pemodelan 3 jalur portal masuk mandiri yang berjalan secara paralel dan independen.
- **Stochastic Arrival Model**: Kedatangan kendaraan otomatis menggunakan **Distribusi Poisson** berdasarkan rata-rata data empiris lapangan.
- **Finite State Machine (FSM) Agen**: Setiap kendaraan bertindak sebagai agen pintar yang memiliki status logis dinamis (_Driving, Servicing, Leaving, Done_).
- **Sensor & Aktuator Otomatis**: Simulasi _loop detector_ fisik yang mendeteksi kendaraan di depan palang pintu untuk memicu pembukaan gerbang.
- **Behavioral Modeling (Pelanggaran)**: Pemodelan kasus penyerobotan portal (_violator_) berdasarkan probabilitas statistik dari data observasi nyata.
- **Automated Data Analytics**: Ekspor grafik otomatis menggunakan **Matplotlib** setelah simulasi selesai untuk menganalisis:
  1. Panjang Antrean Maksimum per interval (Identifikasi _Peak Hour_).
  2. Rata-rata Lama Waktu Tunggu Kendaraan (Efisiensi Sistem).
  3. Frekuensi Kasus Penyerobotan Portal.

---

## Arsitektur Kode (Struktur File)

- `game.py`: Program utama (_Main Loop_) yang mengatur siklus hidup simulasi, sinkronisasi waktu FPS, dan ekspor grafik.
- `state.py`: Manajer global seluruh agen kendaraan (_Global State Management_) yang mengatur manajemen memori dan pengurutan antrean per jalur.
- `vehicle.py`: Mengatur perilaku agen kendaraan, berisi logika penutupan portal pasca-transaksi, pengereman otomatis (_safe distance_), dan sifat penyerobot.
- `portal.py`: Representasi infrastruktur gerbang fisik, sensor deteksi, serta pengumpul data analitik kemacetan _real-time_.
- `map.py`: Visualisasi lingkungan (aspal dan pembatas jalan).
- `utils.py`: Fungsi bantuan untuk konversi format jam digital (`HH:MM:SS`) dan pembaca file JSON.

---

## 💻 Cara Menjalankan

### 1. Prasyarat (Prerequisites)

Pastikan Anda sudah menginstal Python dan pustaka yang dibutuhkan:

```bash
pip install pygame numpy matplotlib pandas
atau
pip install -r requirements.txt

```

### 2. Persiapan Data

Pastikan file database hasil olah data lapangan (hasil_observation.json) sudah berada di direktori utama. Jika belum ada, jalankan skrip pengolah data terlebih dahulu:

```bash
python olah-data.py
```

### 3. Menjalankan Simulasi

Eksekusi file utama simulasi dengan perintah berikut:

```bash
python main.py
```

---

Kontrol Interaktif Real-Time
Saat simulasi sedang berjalan di layar, Anda dapat menekan tombol keyboard berikut untuk melakukan pengujian sensitivitas sistem:

[1], [2], [3] : Mengaktifkan/mematikan mode Gate Maintenance pada Jalur atas, tengah, atau bawah (Palang dipaksa menutup).

[4], [5], [6] : Mengaktifkan/mematikan mode Free Flow pada Jalur atas, tengah, atau bawah (Palang dipaksa membuka terus).

---

## Output Grafik Analisis

Setelah data observasi habis dijalankan dan seluruh mobil telah keluar dari area simulasi, program akan menutup jendela utama secara otomatis dan menghasilkan berkas visualisasi riset di dalam folder `./results`

Penjelasan lebih lanjut bisa diakses di sini: [Simulation and Modeling Antrian Portal FT UGM](https://fanatical-april-fd3.notion.site/Sering-Telat-Kelas-karena-Antrean-Portal-Ini-Penjelasan-Datanya-36fab10f3fae80e0a51be55036bc1e00?source=copy_link)
