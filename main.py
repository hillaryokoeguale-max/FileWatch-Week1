import hashlib
import os


def hash_file(path):
  try:
    hasher = hashlib.sha256()
    with open(path, "rb") as file:
      while chunk := file.read(4096):
        hasher.update(chunk)
    return hasher.hexdigest()
  except FileNotFoundError:
    return "Error: File not found!"


folder = "test_folder"
for filename in os.listdir(folder):
  full_path = os.path.join(folder, filename)
  print(filename, "-->", hash_file(full_path))

print("missing.txt -->", hash_file("test_folder/missing.txt"))