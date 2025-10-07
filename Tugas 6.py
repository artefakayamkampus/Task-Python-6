import time

# --- SISTEM TRANSFER LIST PEMAIN MPL ID ---

# Inisialisasi list untuk menyimpan data pemain
data_pemain = []
selesai = False

while not selesai:
    print("\n--- MENU UTAMA ---")
    print("1. Tambah Data Pemain")
    print("2. Lihat Rekapitulasi Data")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == '1':
        # OPSI 1: TAMBAH DATA MAHASISWA
        while True:
            print("\n--- Tambah Data Pemain ---")
            nama = input("Masukkan Nama Pemain: ")
            nilai = float(input("Masukkan Nilai Akhir: "))
            # Fix: Remove commas and replace decimal comma with a period before converting to float
            biaya_transfer_str = input("Masukkan Biaya Transfer (Rp): ")
            biaya_transfer_str = biaya_transfer_str.replace('.', '').replace(',', '.')
            biaya_transfer = float(biaya_transfer_str)

            print("Memproses data...")
            for i in range(3):
                print(".", end="", flush=True)
                time.sleep(0.5)

            # Menentukan keterangan dan diskon berdasarkan nilai
            if nilai >= 90:
                keterangan = "Transfer Pemain Sukses Class A"
                diskon = 0.30
            elif nilai >= 80:
                keterangan = "Transfer Pemain Sukses Class B"
                diskon = 0.20
            elif nilai >= 70:
                keterangan = "Transfer Pemain Sukses Class C"
                diskon = 0.10
            elif nilai >= 60:
                keterangan = "Trasfer Pemain Sukses Class D"
                diskon = 0.05
            else:
                keterangan = "Tidak Lolos Trasfer"
                diskon = 0.0

            # Hitung total biaya setelah transfer
            potongan = biaya_transfer * diskon
            total_bayar = biaya_transfer - potongan

            # Simpan data ke list
            data_pemain.append({
                "nama": nama,
                "nilai": nilai,
                "keterangan": keterangan,
                "diskon": diskon,
                "total_bayar": total_bayar
            })

            print("\n✓ Data berhasil ditambahkan!")
            print("--- HASIL Trasfer ---")
            print(f"Nama Pemain      : {nama}")
            print(f"Nilai Akhir         : {nilai}")
            print(f"Keterangan          : {keterangan}")
            print(f"Diskon Transfer       : {diskon * 100:.0f}%")
            print(f"Total yang Dibayar  : Rp {total_bayar:,.2f}")

            # Tanya apakah ingin menambah data lagi
            lanjut = input("\nIngin menambah data lain? (y/n): ").strip().lower()
            if lanjut not in ["y", "yes"]:
                break
            continue

    elif pilihan == '2':
        # --- OPSI 2: LIHAT REKAPITULASI ---
        print("\n--- Mempersiapkan rekap data Pemain... ---")
        time.sleep(1)
        print("=" * 60)
        print("REKAPITULASI DATA PEMAIN")
        print("=" * 60)

        if not data_pemain:
            print("Belum ada data pemain yang dimasukkan.")
        else:
            for i, pmn in enumerate(data_pemain, 1):
                print(f"{i}. | Nama: {pmn['nama']} | Nilai: {pmn['nilai']} |")
                # Fix: Correct variable name from mhs to pmn
                print(f"   | Keterangan: {pmn['keterangan']} |")
                print(f"   | Diskon: {pmn['diskon']*100:.0f}% | Bayar: Rp {pmn['total_bayar']:,.2f}")
                print("-" * 60)

    elif pilihan == '3':
        # --- OPSI 3: KELUAR ---
        print("\n--- Keluar dari program... ---")
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
        print("\nTerima kasih! Sampai jumpa di sesi berikutnya.")
        selesai = True

    else:
        print("Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")