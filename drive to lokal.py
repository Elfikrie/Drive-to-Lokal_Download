import os
import gdown

# Otomatis simpan ke folder "dataset_gambar" di sebelah file script Python ini
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(BASE_DIR, 'dataset_gambar')

folder_url = 'https://drive.google.com/drive/folders/15s3up9bu1Hj9QYeA4htzj0Jrn8yawSDi'
gdown.download_folder(url=folder_url, output=output_folder, quiet=False)
print(f"\nSelesai! Semua gambar tersimpan di: {output_folder}")