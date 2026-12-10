#!/usr/bin/env python
# coding: utf-8

# In[ ]:


idMenu = [1, 2, 3, 4, 5, 6]
namaMenu = ["Ice Americano", "Hot Americano","Ice Caffee Latte", "Hot Caffee Latte", "Ice Matcha Latte", "Hot Matcha Latte"]
kategoriMenu = ["Coffee", "Coffee", "Coffee", "Coffee", "Non-Coffee", "Non-Coffee"]
harga = [20000, 20000, 25000, 25000, 30000, 30000]
stok = [20, 20, 20, 20, 10, 10]
riwayatPenjualan = []
angka = 0

def tampil(keranjang = None):
    print(f"\nDaftar Menu")
    print(f"{"ID Menu":<10} | {"Nama Menu":<20} | {"Kategori":<10} | {"Harga":<10} | {"Stok":<10}")

    for i in range(len(namaMenu)):
        if keranjang is None:
            stokTampil = stok[i]

        else:
            stokTampil = stok[i] - sum(keranjang[i])

        print(f"{idMenu[i]:<10} | {namaMenu[i]:<20} | {kategoriMenu[i]:<10} | {harga[i]:<10} | {stokTampil:<10}")

def tambah():
    # tambah menu
    while True:
        inputMenu = input("Masukkan menu yang ingin ditambah. (Input Keluar untuk kembali ke menu utama):").strip().title()

        if inputMenu == "":
            print("Nama menu tidak boleh kosong")
            continue

        elif inputMenu in namaMenu:
            print("Nama menu sudah tersedia")
            continue

        elif inputMenu == "Keluar":
            print("Anda telah kembali ke menu utama")
            return

        break


    # input kategori
    while True:
        inputKategori = input("Masukkan kategori menu. (Pilih antara Coffee atau Non-Coffee):").strip().title()

        if inputKategori == "":
            print("Kategori tidak boleh kosong")
            continue

        elif inputKategori not in ["Coffee", "Non-Coffee"]:
            print("Kategori harus antara Coffee atau Non-Coffee")
            continue
        break

    # input stok
    while True:
        try:
            inputStok = int(input("Masukkan jumlah stok:"))

            if inputStok < 0:
                print("Stok tidak boleh dibawah 0 atau negatif")
                continue
            break

        except ValueError:
            print("Stok harus berupa angka")


    # input harga
    while True:
        try:    
            inputHarga = int(input("Masukkan harga menu:"))

            if inputHarga <= 0:
                print("Harga tidak boleh 0 atau negatif")
                continue
            break

        except ValueError:
            print("Harga harus berupa angka")

    idBaru = max(idMenu, default=0) + 1

    idMenu.append(idBaru)
    namaMenu.append(inputMenu)
    kategoriMenu.append(inputKategori)
    stok.append(inputStok)
    harga.append(inputHarga)

    print("\nMenu telah berhasil ditambahkan")
    tampil()

def hapus():
    tampil()

    while True:
        try:    
            idHapus = int(input("Masukkan nomor ID menu yang ingin dihapus. (Input 0 untuk kembali ke menu utama): "))

            if idHapus == 0:
                print("Anda telah kembali ke menu utama")
                return

            elif idHapus in idMenu:
                indeks = idMenu.index(idHapus)

                print(f"Anda akan menghapus menu: {namaMenu[indeks]}")

                konfirmasiHapus = ""

                while konfirmasiHapus not in ["Ya", "Tidak"]:
                    konfirmasiHapus = input("Apakah anda yakin ingin menghapus menu ini? (Ya / Tidak)").strip().title()

                    if konfirmasiHapus not in ["Ya", "Tidak"]:
                        print("Input harus Ya atau Tidak")


                if konfirmasiHapus == "Ya":
                    del idMenu[indeks]
                    del namaMenu[indeks]
                    del kategoriMenu[indeks]
                    del harga[indeks]
                    del stok[indeks]

                    for i in range(len(idMenu)):
                        idMenu[i] = i + 1

                    print("Menu berhasil dihapus")
                    tampil()

                elif konfirmasiHapus == "Tidak":
                    print("Penghapusan dibatalkan")
                    return

            else:
                print("Nomor ID menu tidak ditemukan")
                continue
            break

        except ValueError:
            print("Nomor ID harus berupa angka!")


def update():
    while True:
        try:
            tampil()
            pilihIndeks = int(input("Masukkan ID Menu yang ingin di ubah. (Input 0 untuk kembali ke menu utama): "))

            if pilihIndeks == 0:
                print("Anda telah kembali ke menu utama")
                return

            elif pilihIndeks not in idMenu:
                print("ID menu tidak ditemukan")
                continue

            indeks = idMenu.index(pilihIndeks)

            print(f"{idMenu[indeks]}\t | {namaMenu[indeks]}\t | {kategoriMenu[indeks]}\t | {harga[indeks]}\t | {stok[indeks]}\t")

            pilihUbah = ""

            while pilihUbah not in ["Nama Menu", "Kategori", "Harga", "Stok"]:
                pilihUbah = input("Pilih kolom mana yang ingin diubah? (Nama Menu / Kategori / Harga / Stok)").strip().title()

                if pilihUbah not in ["Nama Menu", "Kategori", "Harga", "Stok"]:
                    print("Kolom harus pilih antara Nama Menu / Kategori / Harga / Stok")
                    continue

            # Update menu
            if pilihUbah == "Nama Menu":
                while True:
                    namaBaru = input("Masukkan nama baru:").strip().title()

                    if namaBaru == "":
                        print("Nama Baru tidak boleh kosong")
                        continue

                    elif namaBaru == namaMenu[indeks]:
                        print("Nama baru tidak boleh sama dengan nama sebelumnya")
                        continue

                    namaMenu[indeks] = namaBaru
                    break

            # update kategori
            elif pilihUbah == "Kategori":
                while True:
                    kategoriBaru = input("Masukkan kategori baru. (Pilih antara Coffee atau Non-Coffee): ").strip().title()

                    if kategoriBaru == "":
                        print("Kategori tidak boleh kosong")
                        continue

                    elif kategoriBaru not in ["Coffee", "Non-Coffee"]:
                        print("Kategori harus antara Coffee atau Non-Coffee")
                        continue

                    kategoriMenu[indeks] = kategoriBaru
                    break

            elif pilihUbah == "Harga":
                while True:
                    try:
                        hargaBaru = int(input("Masukkan harga baru:"))

                        if hargaBaru <= 0:
                            print("Harga baru tidak boleh 0 atau negatif")
                            continue

                        elif hargaBaru == harga[indeks]:
                            print("Harga baru tidak boleh sama dengan harga sebelumnya")
                            continue

                        harga[indeks] = hargaBaru
                        break

                    except ValueError:
                        print("Harga harus berupa angka dan tidak boleh kosong")

            elif pilihUbah == "Stok":
                while True:
                    try:
                        stokBaru = int(input("Masukkan jumlah stok baru"))

                        if stokBaru < 0:
                            print("Stok baru tidak boleh dibawah 0 atau negatif")
                            continue

                        elif stokBaru == stok[indeks]:
                            print("Stok baru tidak boleh sama dengan sebelumnya")
                            continue

                        stok[indeks] = stokBaru
                        break

                    except ValueError:
                        print("Stok harus berupa angka dan tidak boleh kosong")

            tampil()
            break

        except ValueError:
            print("ID Menu harus berupa angka")


def beli():
    keranjang = []
    beliLagi = "Ya"

    for i in range(len(namaMenu)):
        keranjang.append([0, 0])

    while beliLagi == "Ya":
        # memasukkan ID menu yang ingin dibeli
        while True:
            try:
                tampil(keranjang)

                idBeli = int(input("Masukkan ID menu yang ingin dibeli. (Input 0 untuk kembali ke menu utama): "))

                if idBeli == 0:
                    print("Anda telah kembali ke menu utama")
                    return

                elif idBeli < 0:
                    print("ID tidak boleh negatif")
                    continue

                elif idBeli not in idMenu:
                    print("ID Menu tidak ditemukan")
                    continue

                indeksBeli  = idMenu.index(idBeli)

                # periksa stok menu yang dipilih
                sisaStok = stok[indeksBeli] - sum(keranjang[indeksBeli])

                if sisaStok <= 0:
                    print("Stok menu sudah  habis, pilih menu yang lain")
                    continue

                break

            except ValueError:
                print("ID harus berupa angka")

        # Memilih ukuran minuman
        while True:
            ukuran = input("Pilih ukuran minuman antara Regular / Large:").strip().title()

            if ukuran not in ["Regular", "Large"]:
                print("Ukuran harus antara Regular atau Large")
                continue

            break

        # Memasukkan jumlah menu yang dibeli dan keranjang
        while True:
            try:
                jumlahBeli = int(input("Masukkan jumlah yang ingin dibeli:"))

                if jumlahBeli <= 0:
                    print("Jumlah tidak boleh negatif dan 0")
                    continue

                # Menentukan apakah jumlah yang mau dibeli tidak lebih dari stok
                sisaStok = stok[indeksBeli] - sum(keranjang[indeksBeli])

                if jumlahBeli > sisaStok:
                    print(f"Stok menu sudah habis, sisa stok {namaMenu[indeksBeli]} = {sisaStok}")
                    continue

                break

            except ValueError:
                print("Jumlah harus berupa angka")

        # Memasukkan psanan sesuai ukuran menu
        if ukuran == "Regular":
            keranjang[indeksBeli][0] += jumlahBeli

        elif ukuran == "Large":
            keranjang[indeksBeli][1] += jumlahBeli

        # menampilkan keranjang
        print("\nList menu yang dibeli:")
        print(f"{"ID Menu":<10} | {"Nama Menu":<20} | {"Ukuran":<10} | {"Harga":<10} | {"Jumlah":<10}")

        for i in range(len(keranjang)):
            if keranjang[i][0] > 0:
                print(f"{idMenu[i]:<10} | {namaMenu[i]:<20} | {"Regular":<10} | {harga[i]:<10} | {keranjang[i][0]:<10}")

            if keranjang[i][1] > 0:
                hargaLarge = harga[i] + 3000
                print(f"{idMenu[i]:<10} | {namaMenu[i]:<20} | {"Large":<10} | {hargaLarge:<10} | {keranjang[i][1]:<10}")

        while True:
            beliLagi = input("Apakah ada yang ingin dibeli lagi? (Ya / Tidak)").strip().title()

            if beliLagi not in ["Ya", "Tidak"]:
                print("Jawaban harus antara Ya atau Tidak")
                continue

            break


    # Perhitungan total belanja
    totalBelanja = 0

    print("\nDetail Pembelian:")
    print(f"{"ID Menu":<10} | {"Nama Menu":<20} | {"Ukuran":<10} | {"Jumlah":<10} | {"Harga":<10} | {"Total Harga":<10}")

    for i in range(len(keranjang)):
        if keranjang[i][0] > 0:
            subTotal = keranjang[i][0] * harga[i]
            totalBelanja += subTotal

            print(f"{idMenu[i]:<10} | {namaMenu[i]:<20} | {"Regular":<10} | {keranjang[i][0]:<10} | {harga[i]:<10} | {subTotal:<10}")

        if keranjang[i][1] > 0:
            hargaLarge = harga[i] + 3000
            subTotal = keranjang[i][1] * hargaLarge
            totalBelanja += subTotal

            print(f"{idMenu[i]:<10} | {namaMenu[i]:<20} | {"Large":<10} | {keranjang[i][1]:<10} | {hargaLarge:<10} | {subTotal:<10}")

    # perhitungan diskon
    if totalBelanja >= 100000:
        diskon = totalBelanja * 0.10
    else:
        diskon = 0

    totalBayar = totalBelanja - diskon

    print(f"\nTotal Belanja: Rp{totalBelanja:,.0f}")
    print(f"Diskon: Rp {diskon:,.0f}")
    print(f"Total Bayar: Rp {totalBayar:,.0f}")

    # Pembayaran
    if totalBayar > 0:
        while True:
            try:
                jumlahUang = int(input("Masukkan jumlah uang:"))

                if jumlahUang < totalBayar:
                    kurang = totalBayar - jumlahUang
                    print(f"Uang tidak cukup, Uang kurang RP {kurang}")
                    continue

                if jumlahUang < 0:
                    print("Jumlah uang tidak boleh negatif")
                    continue

                break

            except ValueError:
                print("Jumlah uang harus berupa angka")

        kembalian = jumlahUang - totalBayar
        print("\nTerima kasih, pembayaran berhasil")
        print(f"Uang kembalian: Rp {kembalian}")

    # Pengurangan stok
    for i in range(len(keranjang)):
        stok[i] -= sum(keranjang[i])

    # simpan detail pembelian
    detailPembelian = []

    for i in range(len(keranjang)):
        if keranjang[i][0] > 0:
            detailPembelian.append(
                [namaMenu[i], "Regular", harga[i], keranjang[i][0]]
            )

        if keranjang[i][1] > 0:
            detailPembelian.append(
                [namaMenu[i], "Large", harga[i] + 3000, keranjang[i][1]]
            )

    # Pembukuan
    riwayatPenjualan.append(
        [detailPembelian, totalBelanja, diskon, totalBayar]
    )

    tampil()


def pembukuan():
    print("\n--------------------- RIWAYAT TRANSAKSI COFFEE SHOP ---------------------")

    if len(riwayatPenjualan) == 0:
        print("Belum ada transaksi Penjualan")
        return

    totalPenjualan = 0
    totalDiskon = 0
    totalPendapatan = 0
    totalMinuman = 0

    for i in range(len(riwayatPenjualan)):
        detailPembelian = riwayatPenjualan[i][0]
        totalBelanja = riwayatPenjualan[i][1]
        diskon = riwayatPenjualan[i][2]
        totalBayar = riwayatPenjualan[i][3]

        print(f"\n---------------------------- TRANSAKSI KE {i + 1} -----------------------------")
        print(f"{"Nama Menu":<20} | {"Ukuran":<10} | {"Harga":<10} | {"Jumlah":<10} | {"Subtotal":<10}")

        for j in range(len(detailPembelian)):
            nama = detailPembelian[j][0]
            ukuran = detailPembelian[j][1]
            hargaSatuan = detailPembelian[j][2]
            jumlah = detailPembelian[j][3]

            subTotal = jumlah * hargaSatuan

            print(f"{nama:<20} | {ukuran:<10} | {hargaSatuan:<10} | {jumlah:<10} | {subTotal:<10}")

            totalMinuman += jumlah

        print(f"\nTotal Belanja: Rp{totalBelanja}")
        print(f"Diskon: Rp {diskon}")
        print(f"Total Bayar: Rp {totalBayar}")

        totalPenjualan += totalBelanja
        totalDiskon += diskon
        totalPendapatan += totalBayar


    print("\n-------------------------- RANGKUMAN PENJUALAN --------------------------")
    print(f"Jumlah Transaksi: {len(riwayatPenjualan)}")
    print(f"Jumlah Minuman: {totalMinuman}")
    print(f"Total Penjualan: Rp {totalPenjualan}")
    print(f"Total Diskon: Rp {totalDiskon}")
    print(f"Total Pendapatan: Rp {totalPendapatan}")


while angka != 7:
    print(f"""
Selamat Datang di Aplikasi Coffee Shop Infinity

Pilih program yang ingin dibuka:
1. Tampilkan semua menu
2. Menambah menu
3. Update menu
4. Hapus menu
5. Beli menu
6. Pembukuan
7. Keluar Program
""")

    try:
        angka= int(input("Masukkan angka program yang ingin dijalankan: "))

    except ValueError:
        print("Input harus berupa angka")
        continue

    if angka == 1 :
        tampil()

    elif angka == 2:
        tambah()

    elif angka == 3:
        update()

    elif angka == 4:
        hapus()

    elif angka == 5:
        beli()

    elif angka == 6:
        pembukuan()

    elif angka == 7:
        print("Terima kasih telah menggunakan program Coffee Shop Infinity")
        break

    else:
        print("angka harus antara 1 - 7")
        continue





