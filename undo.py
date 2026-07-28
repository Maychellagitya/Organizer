import os
import shutil


def keluarkan_semua():
    path_downloads = os.path.expanduser("~/Downloads")
    FOLDER_DIABAIKAN = ["ytdownload"]

    semua_item = os.listdir(path_downloads)

    for item in semua_item:
        path_item = os.path.join(path_downloads, item)

        if os.path.isdir(path_item) and item not in FOLDER_DIABAIKAN:
            path_subfolder = path_item
            isi_subfolder = os.listdir(path_subfolder)

            for file_dalam in isi_subfolder:
                path_file_asal = os.path.join(path_subfolder, file_dalam)
                path_file_tujuan = os.path.join(path_downloads, file_dalam)

                if os.path.isfile(path_file_asal):
                    shutil.move(path_file_asal, path_file_tujuan)
                    print(f"Mengeluarkan: {file_dalam}")

            try:
                os.rmdir(path_subfolder)
                print(f"Folder {item}/ berhasil dihapus.")
            except OSError:
                pass

    print("\nBERHASIL! Semua file sudah balik lagi ke luar.")


if __name__ == "__main__":
    keluarkan_semua()
