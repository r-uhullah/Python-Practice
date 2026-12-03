import hashlib
from os import PathLike
import pathlib
import shutil

folder = pathlib.Path(r"C:\Users\user\Desktop\Code\Python\Practice")

# =====================pathlib===========================
# Recurrisive Scan
# def scan_directory(file_path):
#     folder = Path(file_path)
#     for item in folder.rglob("*"):
#         if item.is_dir():
#             continue
#         else:
#             print(item)


# scan_directory(folder)


# def scan_directory(file_path):
#     folder = Path(file_path)
#     for item in folder.rglob("*"):
#         if item.is_dir():
#             continue

#         ext = item.suffix.lower()

#         if ext in extention_count:
#             extention_count[ext] += 1
#         else:
#             extention_count["others"] += 1


# extention_count = {".png": 0, ".pdf": 0, ".txt": 0, ".py": 0, ".cpp": 0, "others": 0}

# scan_directory(folder)

# print(sorted(extention_count[]))


# .iterdir() on surface level only in the main folder
# .rglob("*") everthing all the in the main folder and everything in each forder as well
# for item in folder.iterdir():
#     if item.is_file():
#         print(item, " is a file.")
#     elif item.is_dir():
#         print(item, " is a folder.")
#     else:
#         print(item, " is nither a file or a folder.")


# ================bytes and how to read==================
# with open("secret.txt", "rb") as file:
#     content = file.read(8)

# print(content)

# print(type(content))
# print(content[12])

# data = b"Python"
# for byte in data:
#     print(byte)

# word = "Hello"
# data = word.encode()
# print(data)


# text = b"Python"
# data = text.decode()
# print(data)


# with open("Gemini_Generated_Image_3dqd283dqd283dqd.png", "rb") as file:
#     content = file.read(8)

# print(content)

# with open("secret.txt", "rb") as file:
#     content = file.read(5)

# print(content)
# print(type(content))
# print(len(content))

# with open("secret.txt", "rb") as file:
#     data = file.read(10)

# print(data)
# print(type(data))
# print(len(data))

# PNG = bytes.fromhex("89504E470D0A1A0A")
# JPEG = bytes.fromhex("FFD8FF")
# PDF = b"%PDF-"


# def identify_file_type(file_path):
#     with open(file_path, "rb") as file:
#         signature = file.read(8)

#     if signature.startswith(PNG):
#         print("This is a png file type")
#     elif signature.startswith(JPEG):
#         print("This is a jpeg file type")
#     elif signature.startswith(PNG):
#         print("This is a pdf file type.")
#     else:
#         print("Something else cannot determine.")


# identify_file_type("Image.png")


# PNG = bytes.fromhex("89504E470D0A1A0A")
# JPEG = bytes.fromhex("FFD8FF")
# PDF = b"%PDF-"

# count = {"png": 0, "jpeg": 0, "pdf": 0, "unknown": 0}

# for item in folder.rglob("*"):
#     if item.is_dir():
#         continue

#     with open(item, "rb") as file:
#         signature = file.read(10)

#     if signature.startswith(PNG):
#         count["png"] += 1
#     elif signature.startswith(JPEG):
#         count["jpeg"] += 1
#     elif signature.startswith(PDF):
#         count["pdf"] += 1
#     else:
#         count["unknown"] += 1

# print("Png : ", count["png"])
# print("Jpeg : ", count["jpeg"])
# print("Pdf : ", count["pdf"])
# print("Unknown : ", count["unknown"])


# ==================Hashlib=====================

# data = b"Hello Python"
# result = hashlib.sha256(data)
# print(result.hexdigest())

# hasher = hashlib.sha256()


# with open("secret.txt", "rb") as file:
#     while True:
#         chunk = file.read(4096)

#         if not chunk:
#             break

#         hasher.update(chunk)

# print(hasher.hexdigest())

# saved_hashes = []


# def calculate_hash(file_path):
#     folder = Path(file_path)

#     for item in sorted(folder.rglob("*")):
#         if not item.is_file():
#             continue

#         hasher = hashlib.sha256()

#         with open(item, "rb") as file:
#             while True:
#                 data = file.read(4096)

#                 if not data:
#                     break

#                 hasher.update(data)

#         file_hash = hasher.hexdigest()
#         saved_hashes.append(file_hash)

#     return saved_hashes


# hashed_data = calculate_hash(folder)
# # print("Folder Hash:", hashed_data)
# print("Saved Hashes:", saved_hashes)

# seen = set()
# dublicates = []

# has_dublicates = len(saved_hashes) != len(set(saved_hashes))
# print("Are there dublicates in this file: ", has_dublicates)

# for item in saved_hashes:
#     if item in seen:
#         dublicates.append(item)
#     else:
#         seen.add(item)

# print("Found ", len(dublicates), " dublicates in this folder.")
# for i, item in enumerate(dublicates):
#     print(i + 1, ". ", item)


# def group_files_by_hash(folder_path):
#     file_hashes = {}
#     folder = Path(folder_path)

#     for item in sorted(folder.rglob("*")):
#         if not item.is_file():
#             continue

#         hasher = hashlib.sha256()

#         with open(item, "rb") as file:
#             while True:
#                 data = file.read(4096)
#                 if not data:
#                     break
#                 hasher.update(data)

#         file_hash = hasher.hexdigest()

#         # Creates an empty list if file_hash isn't in the dictionary yet,
#         # then appends the current Path object ('item') to it.
#         file_hashes.setdefault(file_hash, []).append(item)

#     return file_hashes


# # Run the function
# file_hashes = group_files_by_hash(folder)

# # Print only the hashes that have duplicates (more than 1 file)
# print("Duplicate files found:")
# for file_hash, paths in file_hashes.items():
#     if len(paths) > 1:
#         print(f"\nHash: {file_hash}")
#         for path in paths:
#             print(f"  - {path}")


# =========================shutils=============================
# import shutil

# source = Path(r"C:\Users\user\Downloads\image_cfa2073e.jpg")
# destination = Path(r"C:\Users\user\Desktop\Code\Python\Practice")

# shutil.move(source, destination)

destination = pathlib.Path(r"C:\Users\user\Desktop\Code\Python\Practice\File Manger")
source = pathlib.Path(r"C:\Users\user\Desktop\Code\Python\Practice\text.txt")
file = pathlib.Path(r"C:\Users\user\Desktop\practice\C++\prac02.cpp")

# shutil.move(source, destination)
# shutil.copy2(file, destination)

for item in destination.rglob("*"):
    if not item.is_file:
        continue

    extention = item.suffix.lower()
    if extention == ".png":
        destination_folder = destination / "Images"

    elif extention == ".txt":
        destination_folder = destination / "Documents"
    else:
        continue

    destination_folder.mkdir(exist_ok=True)

    location = destination_folder / item.name

    shutil.move(item, location)
