# KODE GABUNGAN (SATU FILE) - Aplikasi Daftar Tugas

# ===== ANGGOTA A (Fitur) =====
daftar_tugas = []

def tambah_tugas(judul):
    tugas = {
        "judul": judul,
        "selesai": False
    }

    daftar_tugas.append(tugas)

    print("Tugas berhasil ditambahkan!")

def tampilkan_tugas():
    print("\n=== DAFTAR TUGAS ===")

    if len(daftar_tugas) == 0:
        print("Belum ada tugas.")
        return

    for nomor, tugas in enumerate(daftar_tugas, start=1):

        if tugas["selesai"]:
            status = "Selesai"
        else:
            status = "Belum selesai"

        print(f"{nomor}. {tugas['judul']} - {status}")

# ===== ANGGOTA B (Validasi) =====

def validasi_judul(judul):
    if judul.strip() == "":
        return False
    return True

def tandai_selesai(daftar_tugas):
    if len(daftar_tugas) == 0:
        print("Belum ada tugas untuk ditandai.")
        return

    print("\n=== PILIH TUGAS ===")
    for nomor, tugas in enumerate(daftar_tugas, start=1):
        print(f"{nomor}. {tugas['judul']}")

    try:
        nomor = int(input("Pilih nomor tugas: "))

        if 1 <= nomor <= len(daftar_tugas):
            daftar_tugas[nomor - 1]["selesai"] = True
            print("Tugas berhasil diselesaikan!")
        else:
            print("Nomor tugas tidak ditemukan.")
    except ValueError:
        print("Masukkan angka yang valid!")

# ===== MENU UTAMA (GABUNGAN) =====

while True:
    print("=" * 30)
    print("   APLIKASI DAFTAR TUGAS")
    print("=" * 30)
    print("1. Tambah tugas")
    print("2. Tampilkan tugas")
    print("3. Tandai tugas selesai")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    # A + B : TAMBAH TUGAS
    if pilihan == "1":
        judul = input("Masukkan nama tugas: ")

        if validasi_judul(judul):
            tambah_tugas(judul)
        else:
            print("Judul tugas tidak boleh kosong!")

    # A : TAMPILKAN TUGAS
    elif pilihan == "2":
        tampilkan_tugas()

    # B : TANDAI SELESAI
    elif pilihan == "3":
        tandai_selesai(daftar_tugas)

    # KELUAR
    elif pilihan == "4":
        print("Terima kasih telah menggunakan aplikasi!")
        break

    else:
        print("Pilihan tidak tersedia!")
