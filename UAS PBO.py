from email import header

from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod
from collections import deque
from datetime import datetime


# ============================================================
# BAGIAN OOP - KELAS PASIEN
# ============================================================

# Kelas Pasien merupakan kelas abstrak sebagai dasar
# untuk membuat berbagai jenis pasien.
# Kelas ini menerapkan Encapsulation dan Abstraction.
class Pasien(ABC):

    def __init__(self, id_pasien, nama, umur, keluhan):
        # Atribut menggunakan tanda "_" sebagai bentuk
        # pembatasan akses langsung dari luar kelas.
        self._id_pasien = id_pasien
        self._nama = nama
        self._umur = umur
        self._keluhan = keluhan
        self._waktu_daftar = datetime.now()

    # Property digunakan untuk mengambil nilai atribut
    # tanpa mengakses atribut internal secara langsung.
    @property
    def id_pasien(self):
        return self._id_pasien

    @property
    def nama(self):
        return self._nama

    @property
    def umur(self):
        return self._umur

    @property
    def keluhan(self):
        return self._keluhan

    @property
    def waktu_daftar(self):
        return self._waktu_daftar

    # Method abstrak yang wajib diimplementasikan
    # oleh setiap kelas turunan untuk menentukan biaya.
    @abstractmethod
    def hitung_biaya(self) -> float:
        pass

    # Method abstrak untuk menentukan prioritas antrian.
    @abstractmethod
    def get_prioritas(self) -> int:
        pass

    # Menghasilkan informasi singkat mengenai pasien.
    def info_singkat(self):
        return f"{self._id_pasien} | {self._nama} | {self.__class__.__name__}"


# Kelas PasienUmum merupakan turunan dari kelas Pasien.
# Menerapkan Inheritance dan memiliki biaya serta prioritas sendiri.
class PasienUmum(Pasien):

    # Menentukan biaya pelayanan pasien umum.
    def hitung_biaya(self):
        return 150_000

    # Nilai 3 menunjukkan prioritas ketiga.
    def get_prioritas(self):
        return 3


# Kelas PasienBPJS merupakan turunan dari kelas Pasien.
class PasienBPJS(Pasien):

    # Biaya pelayanan pasien BPJS ditetapkan sebesar Rp0.
    def hitung_biaya(self):
        return 0

    # Nilai 2 menunjukkan prioritas kedua.
    def get_prioritas(self):
        return 2


# Kelas PasienDarurat merupakan turunan dari kelas Pasien.
class PasienDarurat(Pasien):

    # Menentukan biaya pelayanan pasien darurat.
    def hitung_biaya(self):
        return 500_000

    # Nilai 1 menunjukkan prioritas tertinggi.
    def get_prioritas(self):
        return 1


# ============================================================
# KELAS ANTRIAN
# ============================================================

# Kelas AntrianKlinik bertugas mengelola seluruh proses antrian,
# mulai dari pendaftaran, pemanggilan, hingga riwayat pasien.
class AntrianKlinik:

    def __init__(self):
        # deque digunakan untuk menyimpan pasien yang masih mengantri.
        self._antrian = deque()

        # List digunakan untuk menyimpan pasien yang sudah dipanggil.
        self._riwayat = []

        # Counter digunakan untuk membuat ID pasien secara otomatis.
        self._counter_id = 1

    # Membuat ID pasien secara berurutan, seperti P001, P002, dan seterusnya.
    def generate_id(self):
        id_baru = f"P{self._counter_id:03d}"
        self._counter_id += 1
        return id_baru

    # Menambahkan pasien ke antrian dan mengurutkannya
    # berdasarkan nilai prioritas dari masing-masing jenis pasien.
    def daftar(self, pasien: Pasien):
        self._antrian.append(pasien)
        self._antrian = deque(
            sorted(self._antrian, key=lambda p: p.get_prioritas())
        )

    # Mengambil pasien yang berada di urutan paling depan.
    # Pasien yang dipanggil kemudian dimasukkan ke riwayat.
    # Jika antrian kosong, method mengembalikan None.
    def panggil(self):
        if not self._antrian:
            return None

        pasien = self._antrian.popleft()
        self._riwayat.append(pasien)
        return pasien

    # Mengembalikan daftar pasien yang masih berada dalam antrian.
    def get_antrian(self):
        return list(self._antrian)

    # Mengembalikan daftar seluruh pasien yang sudah dipanggil.
    def get_riwayat(self):
        return self._riwayat

    # Menghitung total pendapatan dari seluruh pasien
    # yang sudah dipanggil berdasarkan biaya masing-masing.
    def total_pendapatan(self):
        return sum(p.hitung_biaya() for p in self._riwayat)

    # Menghitung jumlah pasien yang sudah dilayani
    # berdasarkan jenis pasien: Umum, BPJS, dan Darurat.
    def hitung_tipe(self):
        umum = sum(1 for p in self._riwayat if isinstance(p, PasienUmum))
        bpjs = sum(1 for p in self._riwayat if isinstance(p, PasienBPJS))
        darurat = sum(1 for p in self._riwayat if isinstance(p, PasienDarurat))
        return umum, bpjs, darurat


# ============================================================
# GUI TKINTER
# ============================================================

# Kelas AplikasiKlinik bertugas mengatur tampilan antarmuka
# dan menghubungkan tindakan pengguna dengan proses antrian.
class AplikasiKlinik:

    def __init__(self, root):
        # Menyimpan objek utama Tkinter.
        self.root = root
        self.root.title("Sistem Antrian Klinik - UAS PBO")
        self.root.geometry("1100x800")
        self.root.resizable(False, False)

        # Membuat objek AntrianKlinik untuk mengelola data pasien.
        self.klinik = AntrianKlinik()

        # Menentukan warna yang digunakan pada tampilan aplikasi.
        self.warna_latar = "#F2F7FC"
        self.warna_putih = "#FFFFFF"
        self.warna_biru = "#3977B8"
        self.warna_biru_tua = "#245783"
        self.warna_teks = "#263B50"
        self.warna_abU = "#64788C"
        self.warna_border = "#DCE7F1"

        self.root.configure(bg=self.warna_latar)

        # Mengatur tema dan gaya komponen Tkinter.
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TLabel",
            background=self.warna_putih,
            foreground=self.warna_teks,
            font=("Segoe UI", 10)
        )

        style.configure(
            "TLabelframe",
            background=self.warna_putih,
            bordercolor=self.warna_border,
            relief="solid",
            borderwidth=1
        )

        style.configure(
            "TLabelframe.Label",
            background=self.warna_putih,
            foreground=self.warna_biru_tua,
            font=("Segoe UI", 11, "bold")
        )

        style.configure(
            "TEntry",
            padding=7,
            fieldbackground="#F8FBFE",
            foreground=self.warna_teks
        )

        style.configure(
            "TCombobox",
            padding=7,
            fieldbackground="#F8FBFE",
            foreground=self.warna_teks
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", "#F8FBFE")],
            foreground=[("readonly", self.warna_teks)]
        )

        style.configure(
            "TButton",
            background=self.warna_biru,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 8),
            borderwidth=0
        )

        style.map(
            "TButton",
            background=[
                ("active", self.warna_biru_tua),
                ("pressed", self.warna_biru_tua)
            ],
            foreground=[("active", "#FFFFFF")]
        )

        # Memanggil method untuk membuat seluruh komponen tampilan.
        self._buat_tampilan()

    # Membuat tampilan utama aplikasi, meliputi header,
    # form pendaftaran, daftar antrian, riwayat, dan statistik.
    def _buat_tampilan(self):

        # ====================================================
        # HEADER
        # ====================================================

        header = tk.Frame(
            self.root,
            bg=self.warna_biru_tua,
            height=105
        )
        header.place(x=0, y=0, width=1100, height=105)
        # Memuat logo Sehat Selalu
        import os

        # Mengambil lokasi folder tempat file Python berada
        folder_program = os.path.dirname(os.path.abspath(__file__))

        # Menentukan lokasi gambar logo
        lokasi_logo = os.path.join(
            folder_program,
            "logo_sehat_selalu.png"
        )

        # Membuka gambar logo
        gambar_logo = Image.open(lokasi_logo)
        gambar_logo = gambar_logo.resize((75, 75))

        self.logo_img = ImageTk.PhotoImage(gambar_logo)

        tk.Label(
            header,
            image=self.logo_img,
            bg=self.warna_biru_tua
        ).place(x=20, y=15)

        tk.Label(
            header,
            text="SISTEM ANTRIAN KLINIK",
            font=("Segoe UI", 21, "bold"),
            bg=self.warna_biru_tua,
            fg="#FFFFFF"
        ).place(x=110, y=20)

        tk.Label(
            header,
            text="Aplikasi Pengelolaan Pendaftaran dan Pelayanan Pasien",
            font=("Segoe UI", 10),
            bg=self.warna_biru_tua,
            fg="#DCEBFA"
        ).place(x=113, y=61)

        # ====================================================
        # FRAME KIRI: PENDAFTARAN PASIEN
        # ====================================================

        # Membuat form untuk memasukkan data pasien baru.
        frame_kiri = ttk.LabelFrame(
            self.root,
            text="  Pendaftaran Pasien  ",
            padding=15
        )
        frame_kiri.place(x=15, y=125, width=340, height=430)

        frame_kiri.columnconfigure(0, weight=1)

        ttk.Label(
            frame_kiri,
            text="Nama Pasien"
        ).grid(row=0, column=0, sticky="w", pady=(5, 4))

        # Input nama pasien.
        self.entry_nama = ttk.Entry(
            frame_kiri,
            font=("Segoe UI", 10)
        )
        self.entry_nama.grid(
            row=1, column=0,
            sticky="ew",
            pady=(0, 10),
            ipady=4
        )

        ttk.Label(
            frame_kiri,
            text="Umur"
        ).grid(row=2, column=0, sticky="w", pady=(3, 4))

        # Input umur pasien.
        self.entry_umur = ttk.Entry(
            frame_kiri,
            font=("Segoe UI", 10)
        )
        self.entry_umur.grid(
            row=3, column=0,
            sticky="ew",
            pady=(0, 10),
            ipady=4
        )

        ttk.Label(
            frame_kiri,
            text="Keluhan"
        ).grid(row=4, column=0, sticky="w", pady=(3, 4))

        # Input keluhan yang dialami pasien.
        self.entry_keluhan = ttk.Entry(
            frame_kiri,
            font=("Segoe UI", 10)
        )
        self.entry_keluhan.grid(
            row=5, column=0,
            sticky="ew",
            pady=(0, 10),
            ipady=4
        )

        ttk.Label(
            frame_kiri,
            text="Tipe Pasien"
        ).grid(row=6, column=0, sticky="w", pady=(3, 4))

        # Pilihan jenis pasien yang tersedia.
        self.combo_tipe = ttk.Combobox(
            frame_kiri,
            values=["Umum", "BPJS", "Darurat"],
            state="readonly",
            font=("Segoe UI", 10)
        )
        self.combo_tipe.grid(
            row=7, column=0,
            sticky="ew",
            pady=(0, 12),
            ipady=4
        )
        self.combo_tipe.current(0)

        # Tombol untuk menjalankan proses pendaftaran pasien.
        btn_daftar = ttk.Button(
            frame_kiri,
            text="Daftarkan Pasien",
            command=self.daftar_pasien
        )
        btn_daftar.grid(
            row=8,
            column=0,
            sticky="ew",
            pady=(8, 5),
            ipady=6
        )

        # ====================================================
        # FRAME TENGAH: ANTRIAN SAAT INI
        # ====================================================

        # Menampilkan daftar pasien yang masih menunggu giliran.
        frame_tengah = ttk.LabelFrame(
            self.root,
            text="  Antrian Saat Ini (Prioritas)  ",
            padding=10
        )
        frame_tengah.place(x=370, y=125, width=350, height=430)

        self.list_antrian = tk.Listbox(
            frame_tengah,
            font=("Consolas", 10),
            bg="#F8FBFE",
            fg=self.warna_teks,
            selectbackground="#C7DFF5",
            selectforeground=self.warna_teks,
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.warna_border,
            activestyle="none"
        )
        self.list_antrian.pack(
            fill="both",
            expand=True
        )

        # Tombol untuk memanggil pasien yang berada di urutan terdepan.
        btn_panggil = ttk.Button(
            frame_tengah,
            text="Panggil Pasien Berikutnya",
            command=self.panggil_pasien
        )
        btn_panggil.pack(
            fill="x",
            pady=(10, 0),
            ipady=5
        )

        # ====================================================
        # FRAME KANAN: RIWAYAT PASIEN
        # ====================================================

        # Menampilkan pasien yang sudah selesai dipanggil.
        frame_kanan = ttk.LabelFrame(
            self.root,
            text="  Riwayat Pasien Dipanggil  ",
            padding=10
        )
        frame_kanan.place(x=735, y=125, width=350, height=430)

        self.list_riwayat = tk.Listbox(
            frame_kanan,
            font=("Consolas", 10),
            bg="#F8FBFE",
            fg=self.warna_teks,
            selectbackground="#C7DFF5",
            selectforeground=self.warna_teks,
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.warna_border,
            activestyle="none"
        )
        self.list_riwayat.pack(
            fill="both",
            expand=True
        )

        # ====================================================
        # FRAME BAWAH: STATISTIK KLINIK
        # ====================================================

        # Menampilkan jumlah pasien yang sudah dilayani,
        # sisa antrian, dan total pendapatan klinik.
        frame_stat = ttk.LabelFrame(
            self.root,
            text="  Statistik Klinik  ",
            padding=15
        )
        frame_stat.place(
            x=15,
            y=575,
            width=1070,
            height=210
        )

        # Statistik bagian kiri
        self.label_stat_kiri = ttk.Label(
            frame_stat,
            text="",
            font=("Segoe UI", 11),
            justify="left",
            anchor="nw"
        )
        self.label_stat_kiri.place(
            x=15,
            y=15,
            width=480,
            height=150
        )

        # Statistik bagian kanan
        self.label_stat_kanan = ttk.Label(
            frame_stat,
            text="",
            font=("Segoe UI", 11),
            justify="left",
            anchor="nw"
        )
        self.label_stat_kanan.place(
            x=530,
            y=15,
            width=480,
            height=150
        )

        # Memperbarui tampilan awal ketika aplikasi dijalankan.
        self._update_tampilan()

    # ========================================================
    # FUNGSI PENDAFTARAN PASIEN
    # ========================================================

    # Mengambil data dari form, melakukan validasi,
    # membuat objek pasien, lalu memasukkannya ke antrian.
    def daftar_pasien(self):
        nama = self.entry_nama.get().strip()
        umur_str = self.entry_umur.get().strip()
        keluhan = self.entry_keluhan.get().strip()
        tipe = self.combo_tipe.get()

        # Memeriksa apakah seluruh data wajib sudah diisi.
        if not nama or not umur_str or not keluhan:
            messagebox.showwarning(
                "Peringatan",
                "Semua field harus diisi!"
            )
            return

        # Memastikan umur berupa angka dan berada pada rentang 1-120.
        try:
            umur = int(umur_str)
            if umur <= 0 or umur > 120:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error",
                "Umur harus angka yang valid (1-120)"
            )
            return

        # Membuat ID pasien secara otomatis.
        id_pasien = self.klinik.generate_id()

        # Membuat objek sesuai tipe pasien yang dipilih.
        # Setiap kelas memiliki biaya dan prioritas berbeda.
        if tipe == "Umum":
            pasien = PasienUmum(id_pasien, nama, umur, keluhan)
        elif tipe == "BPJS":
            pasien = PasienBPJS(id_pasien, nama, umur, keluhan)
        else:
            pasien = PasienDarurat(id_pasien, nama, umur, keluhan)

        # Memasukkan objek pasien ke dalam antrian klinik.
        self.klinik.daftar(pasien)

        # Mengosongkan kembali form setelah pendaftaran berhasil.
        self.entry_nama.delete(0, tk.END)
        self.entry_umur.delete(0, tk.END)
        self.entry_keluhan.delete(0, tk.END)
        self.combo_tipe.current(0)

        # Memperbarui daftar antrian dan statistik klinik.
        self._update_tampilan()

        # Menampilkan pemberitahuan bahwa pendaftaran berhasil.
        messagebox.showinfo(
            "Berhasil",
            f"Pasien {nama} berhasil didaftarkan!\nPrioritas: {tipe}"
        )

    # ========================================================
    # FUNGSI MEMANGGIL PASIEN
    # ========================================================

    # Memanggil pasien terdepan dari antrian,
    # memindahkannya ke riwayat, dan menampilkan informasi pasien.
    def panggil_pasien(self):
        pasien = self.klinik.panggil()

        # Memeriksa apakah masih terdapat pasien dalam antrian.
        if pasien is None:
            messagebox.showinfo(
                "Info",
                "Antrian kosong!"
            )
            return

        # Menghitung biaya pelayanan sesuai jenis pasien.
        biaya = pasien.hitung_biaya()

        # Menampilkan informasi pasien yang berhasil dipanggil.
        messagebox.showinfo(
            "Pasien Dipanggil",
            f"Silakan masuk:\n\n"
            f"ID      : {pasien.id_pasien}\n"
            f"Nama    : {pasien.nama}\n"
            f"Tipe    : {pasien.__class__.__name__}\n"
            f"Keluhan : {pasien.keluhan}\n"
            f"Biaya   : Rp {biaya:,}"
        )

        # Memperbarui daftar antrian, riwayat, dan statistik.
        self._update_tampilan()

    # ========================================================
    # FUNGSI MEMPERBARUI TAMPILAN
    # ========================================================

    # Memperbarui seluruh informasi yang ditampilkan pada GUI
    # berdasarkan data terbaru dari objek AntrianKlinik.
    def _update_tampilan(self):

        # Menghapus isi daftar antrian sebelum diperbarui.
        self.list_antrian.delete(0, tk.END)

        # Menampilkan kembali semua pasien yang masih mengantri.
        for p in self.klinik.get_antrian():
            self.list_antrian.insert(
                tk.END,
                p.info_singkat()
            )

        # Menghapus isi daftar riwayat sebelum diperbarui.
        self.list_riwayat.delete(0, tk.END)

        # Menampilkan pasien yang sudah dipanggil beserta biayanya.
        for p in self.klinik.get_riwayat():
            self.list_riwayat.insert(
                tk.END,
                f"{p.info_singkat()} | Rp {p.hitung_biaya():,}"
            )

        # Mengambil jumlah pasien berdasarkan jenis,
        # total pendapatan, dan jumlah pasien yang masih mengantri.
        umum, bpjs, darurat = self.klinik.hitung_tipe()
        total = self.klinik.total_pendapatan()
        sisa = len(self.klinik.get_antrian())

        # Menyusun informasi statistik untuk ditampilkan.
        teks_kiri = (
            f"Pasien sudah dilayani : {len(self.klinik.get_riwayat())}\n"
            f"• Umum     : {umum} orang\n"
            f"• BPJS     : {bpjs} orang\n"
            f"• Darurat  : {darurat} orang"
        )

        teks_kanan = (
            f"Sisa antrian sekarang : {sisa} orang\n\n"
            f"Total Pendapatan      : Rp {total:,}"
        )

        # Memperbarui tampilan statistik
        self.label_stat_kiri.config(text=teks_kiri)
        self.label_stat_kanan.config(text=teks_kanan)


# ============================================================
# MENJALANKAN APLIKASI
# ============================================================

# Bagian ini dijalankan ketika file Python dieksekusi secara langsung.
if __name__ == "__main__":
    # Membuat jendela utama Tkinter.
    root = tk.Tk()

    # Membuat objek aplikasi klinik.
    app = AplikasiKlinik(root)

    # Menjalankan perulangan utama agar aplikasi tetap aktif
    # dan dapat menerima tindakan dari pengguna.
    root.mainloop()
