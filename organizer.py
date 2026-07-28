import os
import shutil

def dapatkan_nama_unik(folder_tujuan, nama_file):
    """Menghasilkan nama file baru jika terjadi bentrok nama."""
    path_tujuan = os.path.join(folder_tujuan, nama_file)
    if not os.path.exists(path_tujuan):
        return path_tujuan

    nama_dasar, ekstensi = os.path.splitext(nama_file)
    counter = 1
    while True:
        nama_baru = f"{nama_dasar} ({counter}){ekstensi}"
        path_baru = os.path.join(folder_tujuan, nama_baru)
        if not os.path.exists(path_baru):
            return path_baru
        counter += 1

def rapikan_downloads():
    path_folder = os.path.expanduser("~/Downloads")

    if not os.path.exists(path_folder):
        print("Folder Downloads tidak ditemukan!")
        return

    try:
        nama_skrip = os.path.basename(__file__)
    except NameError:
        nama_skrip = ""

    KATEGORI_FILE = {
        'Gambar': ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.bmp', '.webp'],
        'Zip': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'Dokumen': ['.pdf', '.docx', '.doc', '.xlsx', '.csv', '.pptx', '.ppt', '.txt'],
        'Video': ['.mp4', '.mkv', '.avi', '.mov', '.flv']
    }

    EKSTENSI_DIABAIKAN = ['.fdmdownload', '.part', '.crdownload']

    semua_item = os.listdir(path_folder)

    for item in semua_item:
        path_item = os.path.join(path_folder, item)

        # Abaikan jika berupa folder, skrip ini sendiri, atau file tersembunyi (seperti .DS_Store)
        if os.path.isdir(path_item) or item == nama_skrip or item.startswith('.'):
            continue

        _, ekstensi = os.path.splitext(item)
        ekstensi = ekstensi.lower()

        # Lewati file unduhan yang belum selesai
        if ekstensi in EKSTENSI_DIABAIKAN:
            print(f"Melewati (dibiarkan): {item}")
            continue

        kategori_ditemukan = False
        folder_tujuan_nama = ""

        for nama_folder, daftar_ekstensi in KATEGORI_FILE.items():
            if ekstensi in daftar_ekstensi:
                folder_tujuan_nama = nama_folder
                kategori_ditemukan = True
                break

        # Jika tidak cocok kategori mana pun (termasuk file tanpa ekstensi), masuk 'Lainnya'
        if not kategori_ditemukan:
            folder_tujuan_nama = 'Lainnya'

        folder_tujuan = os.path.join(path_folder, folder_tujuan_nama)
        if not os.path.exists(folder_tujuan):
            os.makedirs(folder_tujuan)

        # Penanganan bentrok nama & penanganan error saat file terkunci
        path_tujuan_akhir = dapatkan_nama_unik(folder_tujuan, item)
        nama_file_akhir = os.path.basename(path_tujuan_akhir)

        try:
            shutil.move(path_item, path_tujuan_akhir)
            if nama_file_akhir != item:
                print(f"Memindahkan: {item} -> {folder_tujuan_nama}/{nama_file_akhir} (Nama diubah karena bentrok)")
            else:
                print(f"Memindahkan: {item} -> {folder_tujuan_nama}/")
        except Exception as e:
            print(f"Gagal memindahkan {item}: File mungkin sedang digunakan ({e})")

    print("\nSelesai! Folder Downloads sudah rapi.")

if __name__ == "__main__":
    rapikan_downloads()