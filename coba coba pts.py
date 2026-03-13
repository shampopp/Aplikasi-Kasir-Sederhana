print("=" * 110)
print("#                  #🎀 PROJECT 1 PEMROGRAMAN DASAR SEMESTER 2 TAHUN AJARAN 2024-2025 🎀 ##")
print("## 🎊 SELAMAT DATANG DI PROGRAM PEMBAYARAN ATAU KASIR SEDERHANA BERBASIS CONSOLE BAHASA PEMROGRAMAN PYTHON  🎊 ##")
print("                                     ##🎀   KELAS X TEL 8   🎀 ##")
print("=" * 110)

print("\n===== Silahkan Isi Data Anda =====")
print("Nama lengkap = SHARMA YASHA PRAYUDI")
print("Nomor Absen = 28")
print("kelas = X TEL 8")
print("Hari = SENIN")
print("Guru Mata Pelajaran = APDANIEL ALAMSYAH, S.KOM")

username = "111"
password = "111"

def login():
    attempts = 0
    while attempts < 3:
        username1 = input("Masukkan username: ")
        password2 = input("Masukkan password: ")
        if username1 == username and password2 == password:
            print(f'Login berhasil! Selamat datang, {username1}!')
            return True
        else:
            attempts += 1
            print(f"Percobaan Anda {attempts} dari 3\n")
    print("Anda telah melebihi batas percobaan login. Program akan keluar.")
    return False

print("\n")
print("=" * 15)
user = input("Nama Pengguna: ")

jenis_barang = {
    "Baju": 10000,  # Barang A harganya 10.000
    "Celana": 15000,  # Barang B harganya 15.000
    "Rok": 20000   # Barang C harganya 20.000
}

ukuran = {
    "XL": 1000,  # Barang A harganya 10.000
    "L": 500,  # Barang B harganya 15.000
    "XXL": 2000   # Barang C harganya 20.000
}
if login():
    while True:
        # Menampilkan pilihan jenis barang
        print("\nPilihan Jenis Barang:")
        print("A - Baju (Harga: Rp 10.000)")
        print("B - Celana (Harga: Rp 15.000)")
        print("C - Rok (Harga: Rp 20.000)")
        print("Q - Keluar dari Program")

        # Meminta input jenis barang
        pilihan_jenis = input("\nPilih jenis barang (Baju/Celana/Rok) atau Q untuk keluar: ")

        if pilihan_jenis == 'Q':
            print("Terima kasih telah menggunakan program kasir. Sampai jumpa!")
            break  # Keluar dari loop jika memilih Q

        if pilihan_jenis not in jenis_barang:
            print("Pilihan tidak valid! Silakan pilih Baju, Celana, atau Rok.")
            continue  # Kembali ke awal loop jika pilihan tidak valid

        # Meminta input jumlah ukuran dengan tipe data float
        jumlah_ukuran = input(f"Masukkan jumlah ukuran {pilihan_jenis}: ")
        if jumlah_ukuran not in ukuran:
            print("masukan ukuran yang tepat")


        harga = jenis_barang[pilihan_jenis]
        uk = ukuran[jumlah_ukuran]
        total_harga = harga + uk
        print(f"Total Hrga = {total_harga}")

        # Meminta input pembayaran
        while True:
            try:
                bayar = float(input("Masukkan jumlah uang yang dibayarkan: Rp "))
                if bayar < total_harga:
                    print("Uang tidak cukup, coba lagi.")
                else:
                    kembalian = bayar - total_harga
                    break
            except ValueError:
                print("Input tidak valid! Silakan masukkan angka yang valid.")

        # Menampilkan struk pembelian lengkap
        print("\n========================== STRUK PEMBELIAN LENGKAP ==================")
        print(f" Nama Pembeli          : {user}                 ")
        print(f" Jenis Barang          : {pilihan_jenis}        ")
        print(f" Jumlah Ukuran         : {jumlah_ukuran}        ")
        print(f" Harga Satuan          : Rp {harga}             ")
        print(f" Total Harga           : Rp {total_harga}       ")
        print(f" Jumlah Uang Dibayarkan: Rp {bayar}             ")
        print(f" Uang Kembalian        : Rp {kembalian}         ")
        print("=======================================================================")