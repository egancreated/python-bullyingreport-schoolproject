from datetime import datetime

DAFTAR_STATUS = ["Antri", "Proses", "Selesai"]
DAFTAR_JENIS = ["Fisik", "Verbal", "Sosial", "Siber"]
DAFTAR_DAMPAK = ["Belum diketahui", "Fisik", "Mental", "Fisik dan mental"]


def tambah_laporan(data, pelapor, kelas, jenis, dampak, kronologi):
    """Buat laporan baru berstatus Antri, masukkan ke list, lalu kembalikan laporan itu."""
    laporan = {
        "pelapor": pelapor or "Anonim",
        "kelas": kelas,
        "jenis": jenis,
        "dampak": dampak,
        "kronologi": kronologi,
        "status": "Antri",
        "tindak_lanjut": "-",
        "waktu_lapor": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    data.append(laporan)
    return laporan


def nomor_ke_indeks(data, nomor):
    """Nomor di layar mulai dari 1, indeks list mulai dari 0. None kalau nomor tidak ada."""
    if 1 <= nomor <= len(data):
        return nomor - 1
    return None


def ubah_laporan(data, indeks, status_baru, dampak_baru, tindak_lanjut):
    """Ganti status dan dampak. Catatan tindak lanjut hanya diganti kalau diisi."""
    laporan = data[indeks]
    laporan["status"] = status_baru
    laporan["dampak"] = dampak_baru
    if tindak_lanjut:
        laporan["tindak_lanjut"] = tindak_lanjut
    return laporan


def hapus_laporan(data, indeks):
    """Hapus laporan dan kembalikan datanya. Hanya laporan Selesai yang boleh dihapus (None kalau ditolak)."""
    if data[indeks]["status"] != "Selesai":
        return None
    return data.pop(indeks)


def rekap(data, kunci, daftar_nilai):
    """Hitung jumlah laporan per nilai (misal per status atau per dampak) dengan loop dan dictionary."""
    hasil = {}
    for nilai in daftar_nilai:
        hasil[nilai] = 0
    for laporan in data:
        if laporan[kunci] in hasil:
            hasil[laporan[kunci]] += 1
    return hasil


# Uji mandiri: jalankan "python logika.py". Tidak ikut jalan saat dipanggil dari main.py.
if __name__ == "__main__":
    contoh = []
    tambah_laporan(contoh, "", "X RPL 1", "Verbal", "Mental", "Diejek setiap hari")
    tambah_laporan(contoh, "Dina", "X RPL 2", "Siber", "Belum diketahui", "Fotonya disebar")
    assert contoh[0]["pelapor"] == "Anonim"
    assert nomor_ke_indeks(contoh, 2) == 1
    assert nomor_ke_indeks(contoh, 3) is None
    assert hapus_laporan(contoh, 0) is None
    ubah_laporan(contoh, 0, "Selesai", "Mental", "Dirujuk ke guru BK")
    ubah_laporan(contoh, 1, "Proses", "Mental", "")
    assert contoh[1]["tindak_lanjut"] == "-"
    assert rekap(contoh, "status", DAFTAR_STATUS) == {"Antri": 0, "Proses": 1, "Selesai": 1}
    assert rekap(contoh, "dampak", DAFTAR_DAMPAK)["Mental"] == 2
    assert hapus_laporan(contoh, 0)["jenis"] == "Verbal"
    print("Semua uji logika lulus.")
