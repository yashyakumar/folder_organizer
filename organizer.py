import os
import shutil

folder_to_sort = '/home/unknown/Downloads/testing'

if not os.path.exists(folder_to_sort):
    print('The folder path specified does not exist. Please check the path again.')
    exit(1)

# Map extensions to folder names
ext_map = {
    '.pdf': 'pdfs',
    '.docx': 'docs',
    '.doc': 'docs',
    '.txt': 'texts',
    '.xlsx': 'excels',
    '.xls': 'excels',
    '.pptx': 'ppts',
    '.ppt': 'ppts',
    '.jpg': 'images',
    '.jpeg': 'images',
    '.png': 'images'
}

# Create folders if they don't exist
# for folder in set(ext_map.values()):
#     folder_path = os.path.join(folder_to_sort, folder)
#     os.makedirs(folder_path, exist_ok=True)

for filename in os.listdir(folder_to_sort):
    file_path = os.path.join(folder_to_sort, filename)
    if os.path.isdir(file_path):
        continue  # Skip directories
    _, ext = os.path.splitext(filename)
    ext = ext.lower()
    folder_name = ext_map.get(ext)
    if folder_name:
        dest_folder = os.path.join(folder_to_sort, folder_name)
        if not os.path.exists(dest_folder):
            os.makedirs(dest_folder)
        try:
            shutil.move(file_path, dest_folder)
            print(f'Moved: {filename} -> {folder_name}')
        except Exception as e:
            print(f'Error moving {filename}: {e}')