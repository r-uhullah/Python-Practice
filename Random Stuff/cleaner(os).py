import os
import shutil

os.chdir(r"C:\Users\user\Downloads")

FOLDERS = {
    "Images": (".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"),
    "Archives": (".zip", ".rar", ".7z", ".tar", ".gz"),
    "Documents": (".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx", ".epub"),
    "Installers": (".exe", ".msi", ".iso"),
    "Code": (".py", ".cpp", ".c", ".html", ".css", ".js", ".jsx", ".json"),
    "Videos": (".mp4", ".mkv", ".avi", ".mov", ".webm"),
}


for item in os.listdir():
    if not os.path.isfile(item):
        continue

    name = item.lower()
    moved = False

    for folder, extensions in FOLDERS.items():
        if name.endswith(extensions):
            os.makedirs(folder, exist_ok=True)
            shutil.move(item, os.path.join(folder, item))
            moved = True
            break

    if not moved:
        os.makedirs("Others", exist_ok=True)
        shutil.move(item, os.path.join("Others", item))
