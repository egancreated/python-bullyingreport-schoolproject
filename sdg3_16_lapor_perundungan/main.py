import logika
import db_manager


def input_angka(pesan):
    """Minta angka bulat lebih dari 0. Ulangi sampai input benar, lalu kembalikan angkanya."""
    while True:
        try:
            angka = int(input(pesan))
        except ValueError:
            print("  [!] Harus angka, bukan huruf. Coba lagi.")
            continue
        if angka <= 0:
            print("  [!] Angka harus lebih dari 0. Coba lagi.")
            continue
        return angka


def input_teks(pesan):
    """Minta teks yang tidak boleh kosong, lalu kembalikan teksnya."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  [!] Tidak boleh kosong.")


def pilih_dari(daftar, judul):
    """Tampilkan pilihan bernomor dan kembalikan isi yang dipilih."""
    for nomor, isi in enumerate(daftar, start=1):
        print(f"  {nomor}. {isi}")
    while True:
        nomor = input_angka(f"Pilih {judul}: ")
        if nomor <= len(daftar):
            return daftar[nomor - 1]
        print("  [!] Pilihan tidak ada.")


def tampilkan_laporan(data):
    """Cetak semua laporan dalam bentuk tabel."""
    if not data:
        print("Belum ada laporan.")
        return
    print(f"{'No':<4}{'Pelapor':<12}{'Kelas':<10}{'Jenis':<8}{'Status':<9}{'Waktu':<18}Tindak lanjut")
    print("-" * 85)
    for nomor, laporan in enumerate(data, start=1):
        print(f"{nomor:<4}{laporan['pelapor']:<12}{laporan['kelas']:<10}{laporan['jenis']:<8}"
              f"{laporan['status']:<9}{laporan['waktu_lapor']:<18}{laporan['tindak_lanjut']}")
        print(f"    Dampak: {laporan['dampak']} | Kronologi: {laporan['kronologi']}")


def pilih_laporan(data):
    """Tampilkan tabel, minta nomor, kembalikan indeks list atau None kalau tidak valid."""
    tampilkan_laporan(data)
    if not data:
        return None
    nomor = input_angka("Nomor laporan: ")
    indeks = logika.nomor_ke_indeks(data, nomor)
    if indeks is None:
        print(f"  [!] Nomor {nomor} tidak ada di daftar.")
    return indeks


def tampilkan_rekap(data):
    """Cetak jumlah laporan per status (SDG 16) dan per dampak kesehatan (SDG 3)."""
    print("Rekap per status penanganan:")
    for status, jumlah in logika.rekap(data, "status", logika.DAFTAR_STATUS).items():
        print(f"  {status:<17}: {jumlah} laporan")
    print("Rekap per dampak kesehatan:")
    for dampak, jumlah in logika.rekap(data, "dampak", logika.DAFTAR_DAMPAK).items():
        print(f"  {dampak:<17}: {jumlah} laporan")
    print(f"  {'Total':<17}: {len(data)} laporan")


def main():
    data = db_manager.muat_data()
    while True:
        print("\n=== LAPOR PERUNDUNGAN & DAMPAK KESEHATAN (SDG 3 & 16) ===")
        print("1. Buat laporan baru")
        print("2. Lihat semua laporan")
        print("3. Ubah status / dampak / tindak lanjut (guru BK / wali kelas)")
        print("4. Hapus laporan yang sudah Selesai")
        print("5. Rekap status dan dampak")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            pelapor = input("Nama pelapor (Enter = Anonim): ").strip()
            kelas = input_teks("Kelas korban          : ")
            jenis = pilih_dari(logika.DAFTAR_JENIS, "jenis perundungan")
            dampak = pilih_dari(logika.DAFTAR_DAMPAK, "dampak kesehatan")
            kronologi = input_teks("Kronologi singkat     : ")
            laporan = logika.tambah_laporan(data, pelapor, kelas, jenis, dampak, kronologi)
            db_manager.simpan_data(data)
            print(f"Laporan nomor {len(data)} tercatat atas nama {laporan['pelapor']}.")
        elif pilihan == "2":
            tampilkan_laporan(data)
        elif pilihan == "3":
            indeks = pilih_laporan(data)
            if indeks is not None:
                status = pilih_dari(logika.DAFTAR_STATUS, "status")
                dampak = pilih_dari(logika.DAFTAR_DAMPAK, "dampak kesehatan")
                catatan = input("Catatan tindak lanjut (Enter = tidak diubah): ").strip()
                laporan = logika.ubah_laporan(data, indeks, status, dampak, catatan)
                db_manager.simpan_data(data)
                print(f"Laporan diperbarui: {laporan['status']}.")
        elif pilihan == "4":
            indeks = pilih_laporan(data)
            if indeks is not None:
                yakin = input("Yakin hapus laporan ini? (y/n): ").strip().lower()
                if yakin == "y":
                    laporan = logika.hapus_laporan(data, indeks)
                    if laporan is None:
                        print("  [!] Hanya laporan berstatus Selesai yang boleh dihapus.")
                    else:
                        db_manager.simpan_data(data)
                        print(f"Laporan dari {laporan['pelapor']} dihapus.")
                else:
                    print("Batal menghapus.")
        elif pilihan == "5":
            tampilkan_rekap(data)
        elif pilihan == "0":
            print("Sampai jumpa. Data sudah tersimpan.")
            break
        else:
            print("  [!] Menu tidak ada. Pilih 0-5.")


main()
