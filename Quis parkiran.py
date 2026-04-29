from collections import deque

jenis_kendaraan = ("Motor", "Mobil", "Truk")

data_kendaraan = {}      
antrian_masuk = deque()  
riwayat_keluar = []     
antrian_prioritas = deque()

kapasitas_parkir = 10


def tambah_kendaraan():
    plat = input("Plat nomor: ")
    jenis = input("Jenis (Motor/Mobil/Truk): ")
    waktu = input("Waktu masuk: ")

    if jenis not in jenis_kendaraan:
        print(" Jenis tidak valid!")
        return

    data_kendaraan[plat] = {"jenis": jenis, "waktu": waktu}
    print("Kendaraan ditambahkan")

def tampilkan_kendaraan():
    if not data_kendaraan:
        print("Tidak ada kendaraan")
        return
    for plat, info in data_kendaraan.items():
        print(f"{plat} | {info['jenis']} | {info['waktu']}")

def cari_kendaraan():
    plat = input("Masukkan plat: ")
    if plat in data_kendaraan:
        print(data_kendaraan[plat])
    else:
        print("Tidak ditemukan")

def hapus_kendaraan(plat):
    if plat in data_kendaraan:
        del data_kendaraan[plat]

def tambah_antrian():
    plat = input("Plat nomor: ")
    antrian_masuk.append(plat)
    print("Masuk antrian")

def proses_masuk():
    if antrian_masuk:
        plat = antrian_masuk.popleft()
        print(f"{plat} masuk parkir")
    else:
        print("Antrian kosong")

def kendaraan_keluar():
    plat = input("Plat keluar: ")
    if plat in data_kendaraan:
        riwayat_keluar.append(plat)
        hapus_kendaraan(plat)
        print("Kendaraan keluar")
    else:
        print("Tidak ditemukan")

def batal_keluar():
    if riwayat_keluar:
        plat = riwayat_keluar.pop()
        print(f"Keluar dibatalkan: {plat}")
    else:
        print("Tidak ada data")

def masuk_prioritas():
    plat = input("Plat: ")
    darurat = input("Darurat? (y/n): ")

    if darurat.lower() == "y":
        antrian_prioritas.appendleft(plat)
        print("Masuk depan (prioritas)")
    else:
        antrian_prioritas.append(plat)
        print("Masuk belakang")

def proses_prioritas():
    if antrian_prioritas:
        plat = antrian_prioritas.popleft()
        print(f"Diproses: {plat}")
    else:
        print("Kosong")

def hitung_kendaraan():
    print(f"Jumlah kendaraan: {len(data_kendaraan)}")

def slot_tersedia():
    print(f"Sisa slot: {kapasitas_parkir - len(data_kendaraan)}")

def jenis_terbanyak():
    hitung = {"Motor":0, "Mobil":0, "Truk":0}

    for info in data_kendaraan.values():
        hitung[info["jenis"]] += 1

    terbanyak = max(hitung, key=hitung.get)
    print(f"Jenis terbanyak: {terbanyak}")

def menu():
    while True:
        print("\n=== SISTEM PARKIR ===")
        print("1. Tambah Kendaraan")
        print("2. Tampilkan Kendaraan")
        print("3. Cari Kendaraan")
        print("4. Antrian Masuk")
        print("5. Proses Masuk")
        print("6. Kendaraan Keluar")
        print("7. Batal Keluar")
        print("8. Prioritas Masuk")
        print("9. Proses Prioritas")
        print("10. Jumlah Kendaraan")
        print("11. Slot Tersedia")
        print("12. Jenis Terbanyak")
        print("0. Keluar")

        pilih = input("Pilih: ")

        if pilih == "1":
            tambah_kendaraan()
        elif pilih == "2":
            tampilkan_kendaraan()
        elif pilih == "3":
            cari_kendaraan()
        elif pilih == "4":
            tambah_antrian()
        elif pilih == "5":
            proses_masuk()
        elif pilih == "6":
            kendaraan_keluar()
        elif pilih == "7":
            batal_keluar()
        elif pilih == "8":
            masuk_prioritas()
        elif pilih == "9":
            proses_prioritas()
        elif pilih == "10":
            hitung_kendaraan()
        elif pilih == "11":
            slot_tersedia()
        elif pilih == "12":
            jenis_terbanyak()
        elif pilih == "0":
            print("Keluar program")
            break
        else:
            print("Pilihan tidak valid")
menu()