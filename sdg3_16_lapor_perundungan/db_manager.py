import json
import os

# Simpan data.json di folder yang sama dengan file kode ini,
# supaya aman walaupun program dijalankan dari folder lain.
FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_DATA = os.path.join(FOLDER, "data.json")
FILE_RUSAK = os.path.join(FOLDER, "data_rusak.json")


def muat_data():
    """Baca list laporan dari data.json. Mengembalikan list of dictionary."""
    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("[Info] data.json belum ada. Mulai dengan daftar laporan kosong.")
        return []
    except json.JSONDecodeError:
        # File rusak tidak langsung ditimpa, tapi disimpan dulu agar bisa dicek.
        os.replace(FILE_DATA, FILE_RUSAK)
        print("[Peringatan] data.json rusak. File lama disimpan sebagai data_rusak.json.")
        return []


def simpan_data(data):
    """Tulis list laporan ke data.json. Mengembalikan jumlah data yang disimpan."""
    with open(FILE_DATA, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
    return len(data)
