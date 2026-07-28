import os
import shutil

def rapikan_downloads():
    # Mengambil jalur folder Downloads secara otomatis
    path_folder = os.path.expanduser("~/Downloads")

    if not os.path.exists(path_folder):
        print("Folder Downloads tidak ditemukan!")
        return

    # Ambil nama skrip ini sendiri agar tidak ikut dipindahkan
    try:
        nama_skrip = os.path.basename(__file__)
    except NameError:
        nama_skrip = ""

    # Pemetaan format file ke nama folder gabungan
    KATEGORI_FILE = {
        'Gambar': ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.bmp', '.webp'],
        'Zip': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'Dokumen': ['.pdf', '.docx', '.doc', '.xlsx', '.csv', '.pptx', '.ppt', '.txt'],
        'Video': ['.mp4', '.mkv', '.avi', '.mov', '.flv']
    }

    # Format file yang sengaja dibiarkan (tidak dipindah)
    EKSTENSI_DIABAIKAN = ['.fdmdownload', '.part', '.crdownload']

    semua_item = os.listdir(path_folder)

    for item in semua_item:
        path_item = os.path.join(path_folder, item)

        # Abaikan jika berupa folder atau skrip ini sendiri
        if os.path.isdir(path_item) or item == nama_skrip:
            continue

        _, ekstensi = os.path.splitext(item)
        ekstensi = ekstensi.lower()

        # Lewati file FDM atau download-an yang belum selesai
        if ekstensi in EKSTENSI_DIABAIKAN:
            print(f"Melewati (dibiarkan): {item}")
            continue

        kategori_ditemukan = False
        for nama_folder, daftar_ekstensi in KATEGORI_FILE.items():
            if ekstensi in daftar_ekstensi:
                folder_tujuan = os.path.join(path_folder, nama_folder)
                if not os.path.exists(folder_tujuan):
                    os.makedirs(folder_tujuan)

                shutil.move(path_item, os.path.join(folder_tujuan, item))
                print(f"Memindahkan: {item} -> {nama_folder}/")
                kategori_ditemukan = True
                break

        # File lainnya yang tidak masuk kategori di atas masuk ke folder 'Lainnya'
        if not kategori_ditemukan and ekstensi != '':
            folder_lainnya = os.path.join(path_folder, 'Lainnya')
            if not os.path.exists(folder_lainnya):
                os.makedirs(folder_lainnya)
            shutil.move(path_item, os.path.join(folder_lainnya, item))
            print(f"Memindahkan: {item} -> Lainnya/")

    print("\nSelesai! Folder Downloads sudah rapi.")

if __name__ == "__main__":
    rapikan_downloads()