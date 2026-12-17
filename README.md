# SEHAT SELALU – SISTEM ANTRIAN KLINIK

## Deskripsi Project

Sehat Selalu merupakan aplikasi Sistem Antrian Klinik berbasis Python dengan Graphical User Interface (GUI) menggunakan Tkinter.

Aplikasi ini dirancang untuk membantu pengelolaan pendaftaran pasien, pengaturan prioritas antrian, pemanggilan pasien, pencatatan riwayat pelayanan, serta pemantauan statistik klinik.

Project ini dikembangkan dengan menerapkan konsep Object-Oriented Programming (OOP).

## Fitur Aplikasi

- **Pendaftaran Pasien:** Memasukkan nama, umur, keluhan, dan jenis pasien.
- **ID Pasien Otomatis:** Setiap pasien mendapatkan ID secara otomatis, seperti P001, P002, dan seterusnya.
- **Prioritas Antrian:** Mengatur urutan pasien berdasarkan jenis pelayanan.
- **Pemanggilan Pasien:** Memanggil pasien berdasarkan urutan prioritas.
- **Riwayat Pasien:** Menampilkan daftar pasien yang sudah dipanggil.
- **Statistik Klinik:** Menampilkan jumlah pasien yang sudah dilayani berdasarkan jenis pasien.
- **Informasi Antrian:** Menampilkan jumlah pasien yang masih menunggu.
- **Total Pendapatan:** Menghitung total pendapatan berdasarkan pasien yang sudah dilayani.

## Jenis Pasien dan Prioritas

| Jenis Pasien | Prioritas | Biaya |
|---|---|---|
| Darurat | 1 (Tertinggi) | Rp500.000 |
| BPJS | 2 | Rp0 |
| Umum | 3 | Rp150.000 |

Pasien dengan tingkat prioritas lebih tinggi akan dipanggil terlebih dahulu.

## Teknologi yang Digunakan

- Python 3
- Tkinter – Pembuatan antarmuka aplikasi.
- Pillow – Pengolahan dan penampilan gambar logo.
- Collections (deque) – Pengelolaan data antrian.
- Datetime – Pencatatan waktu pendaftaran.
- Git dan GitHub – Pengelolaan versi dan penyimpanan project.

## Konsep Object-Oriented Programming (OOP)

Project ini menerapkan empat konsep utama OOP:

1. **Encapsulation:** Menggunakan atribut internal dan property untuk mengatur akses terhadap data pasien.
2. **Inheritance:** Menggunakan kelas turunan PasienUmum, PasienBPJS, dan PasienDarurat dari kelas Pasien.
3. **Abstraction:** Menggunakan Abstract Base Class (ABC) dan method abstrak untuk menentukan struktur dasar kelas pasien.
4. **Polymorphism:** Mengimplementasikan method hitung_biaya() dan get_prioritas() dengan perilaku berbeda pada setiap jenis pasien.

## Struktur Folder

```text
SehatSelalu_Sistem-Antrian-Klinik/
│
├── UAS PBO.py
├── logo_sehat_selalu.png
└── README.md
```

## Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:

- Python versi 3.x
- Visual Studio Code atau editor Python lainnya.
- Library Pillow.

## Instalasi dan Menjalankan Aplikasi

**1. Clone Repository**

```bash
git clone https://github.com/pashaherianto/SehatSelalu-Sistem-Antrian-Klinik.git
```

**2. Masuk ke Folder Project**

```bash
cd SehatSelalu-Sistem-Antrian-Klinik
```

**3. Install Library Pillow**

```bash
pip install pillow
```

**4. Jalankan Aplikasi**

```bash
python "UAS PBO.py"
```

Pastikan file logo_sehat_selalu.png berada dalam folder yang sama dengan file Python.

## Identitas Project

| Keterangan | Detail |
|---|---|
| Nama Aplikasi | Sehat Selalu – Sistem Antrian Klinik |
| Platform | Desktop |
| Bahasa Pemrograman | Python |
| Framework GUI | Tkinter |
| Konsep Pemrograman | Object-Oriented Programming |

## Tujuan Project

Project ini dibuat sebagai bagian dari tugas Ujian Akhir Semester (UAS) mata kuliah Pemrograman Berorientasi Objek (PBO).

Tujuan pengembangan aplikasi ini adalah menerapkan konsep OOP dalam pembuatan aplikasi desktop sederhana yang dapat membantu proses administrasi dan pengelolaan antrian pasien di klinik.

---

**SEHAT SELALU**

*Sistem Antrian Klinik*
