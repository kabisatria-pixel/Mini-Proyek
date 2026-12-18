#prompt untuk AI yang kelompok kami gunakan : 
#-analisis tahapan yang ada di dalam screenshot tersebut (screenshot penugasan di classroom)
#-buat sebuah program menggunakan python di thonny, Rekap presensi mahasiswa (persentase kehadiran, daftar yang di bawah 75%)

#  PROGRAM REKAP PRESENSI MAHASISWA

BATAS_MINIMAL = 75  # persen

# Data contoh: nama -> daftar presensi per pertemuan
# H = Hadir, I = Izin, S = Sakit, A = Alpa
data_presensi = {
    "2601001": {"nama": "Bruce Banner",   "presensi": list("HHHHHHHHHHHHHHHH")},
    "2601002": {"nama": "Franklin Klinton",   "presensi": list("HHAHHHAHHHAAHHHA")},
    "2601003": {"nama": "Michael de Santa",  "presensi": list("HHHHIHHHHHHHSHHH")},
    "2601004": {"nama": "Victor Von Doom", "presensi": list("AHAHAHHAHAHHAHAH")},
    "2601005": {"nama": "Trevor Philips",    "presensi": list("HHHHHHAHHHHHHHHH")},
}

#bagian yg menghitung rekap kehadiran mahasiswa

def hitung_rekap(presensi):
    """Mengembalikan jumlah tiap status dan persentase hadir."""
    total = len(presensi)
    hadir = presensi.count("H")
    izin = presensi.count("I")
    sakit = presensi.count("S")
    alpa = presensi.count("A")
    persen = (hadir / total * 100) if total > 0 else 0
    return hadir, izin, sakit, alpa, total, persen

def garis(panjang=78):
    print("-" * panjang)

# Bagian untuk menampilkan rekap presensi mahasiswa
def tampilkan_rekap():
    if not data_presensi:
        print("\nBelum ada data mahasiswa.")
        return
    print("\n" + "REKAP PRESENSI MAHASISWA".center(78))
    garis()
    print(f"{'No':<4}{'NIM':<10}{'Nama':<18}{'H':>4}{'I':>4}{'S':>4}{'A':>4}"
          f"{'Total':>7}{'Persen':>9}  {'Status':<10}")
    garis()
    for no, (nim, mhs) in enumerate(data_presensi.items(), start=1):
        h, i, s, a, total, persen = hitung_rekap(mhs["presensi"])
        status = "AMAN" if persen >= BATAS_MINIMAL else "KURANG"
        print(f"{no:<4}{nim:<10}{mhs['nama']:<18}{h:>4}{i:>4}{s:>4}{a:>4}"
              f"{total:>7}{persen:>8.2f}%  {status:<10}")
    garis()
    print("Keterangan: H=Hadir, I=Izin, S=Sakit, A=Alpa")

    # Bagian untuk menampilkan mahasiswa dengan kehadiran di bawah batas minimal

def tampilkan_di_bawah_batas():
    print(f"\nDAFTAR MAHASISWA DENGAN KEHADIRAN DI BAWAH {BATAS_MINIMAL}%")
    garis(55)
    print(f"{'No':<4}{'NIM':<10}{'Nama':<20}{'Hadir':>9}{'Persen':>10}")
    garis(55)
    no = 0
    for nim, mhs in data_presensi.items():
        h, i, s, a, total, persen = hitung_rekap(mhs["presensi"])
        if persen < BATAS_MINIMAL:
            no += 1
            print(f"{no:<4}{nim:<10}{mhs['nama']:<20}{f'{h}/{total}':>9}{persen:>9.2f}%")
    if no == 0:
        print("Semua mahasiswa memenuhi batas kehadiran.")
    garis(55)
    print(f"Jumlah mahasiswa di bawah {BATAS_MINIMAL}%: {no} orang")

# Bagian untuk menampilkan statistik kehadiran kelas

def tampilkan_statistik():
    if not data_presensi:
        print("\nBelum ada data mahasiswa.")
        return
    semua = [(mhs["nama"], hitung_rekap(mhs["presensi"])[5])
             for mhs in data_presensi.values()]
    rata = sum(p for _, p in semua) / len(semua)
    tertinggi = max(semua, key=lambda x: x[1])
    terendah = min(semua, key=lambda x: x[1])
    print("\nSTATISTIK KEHADIRAN KELAS")
    garis(45)
    print(f"Jumlah mahasiswa      : {len(semua)}")
    print(f"Rata-rata kehadiran   : {rata:.2f}%")
    print(f"Kehadiran tertinggi   : {tertinggi[0]} ({tertinggi[1]:.2f}%)")
    print(f"Kehadiran terendah    : {terendah[0]} ({terendah[1]:.2f}%)")
    garis(45)

# Bagian untuk menambah dan menghapus data 

def input_presensi(jumlah_pertemuan):
    presensi = []
    for p in range(1, jumlah_pertemuan + 1):
        while True:
            st = input(f"  Pertemuan {p} (H/I/S/A): ").strip().upper()
            if st in ("H", "I", "S", "A"):
                presensi.append(st)
                break
            print("  Input salah! Masukkan H, I, S, atau A.")
    return presensi

# Bagian untuk menambah data mahasiswa

def input_angka(pesan):
    while True:
        try:
            nilai = int(input(pesan))
            if nilai > 0:
                return nilai
            print("Angka harus lebih dari 0.")
        except ValueError:
            print("Masukkan angka yang valid.")

# Bagian untuk menambah data mahasiswa

def tambah_mahasiswa():
    print("\nTAMBAH DATA MAHASISWA")
    nim = input("NIM  : ").strip()
    if nim == "":
        print("NIM tidak boleh kosong.")
        return
    if nim in data_presensi:
        print("NIM sudah terdaftar!")
        return
    nama = input("Nama : ").strip()
    jumlah = input_angka("Jumlah pertemuan: ")
    presensi = input_presensi(jumlah)
    data_presensi[nim] = {"nama": nama, "presensi": presensi}
    persen = hitung_rekap(presensi)[5]
    print(f"Data {nama} tersimpan. Kehadiran: {persen:.2f}%")

# Bagian untuk menghapus data mahasiswa
def hapus_mahasiswa():
    nim = input("\nMasukkan NIM yang akan dihapus: ").strip()
    if nim in data_presensi:
        nama = data_presensi.pop(nim)["nama"]
        print(f"Data {nama} berhasil dihapus.")
    else:
        print("NIM tidak ditemukan.")

# Bagian menu utama / tampilan menu
def menu():
    while True:
        print("\n" + "=" * 40)
        print("   SISTEM REKAP PRESENSI MAHASISWA")
        print("=" * 40)
        print("1. Tampilkan rekap presensi")
        print(f"2. Daftar mahasiswa kehadiran < {BATAS_MINIMAL}%")
        print("3. Statistik kehadiran kelas")
        print("4. Tambah data mahasiswa")
        print("5. Hapus data mahasiswa")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_rekap()
        elif pilihan == "2":
            tampilkan_di_bawah_batas()
        elif pilihan == "3":
            tampilkan_statistik()
        elif pilihan == "4":
            tambah_mahasiswa()
        elif pilihan == "5":
            hapus_mahasiswa()
        elif pilihan == "0":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    menu()
