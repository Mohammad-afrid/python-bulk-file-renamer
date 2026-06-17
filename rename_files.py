import os

folder = "files_to_rename"

files = os.listdir(folder)

for index, file in enumerate(files, start=1):
    extension = os.path.splitext(file)[1]

    new_name = f"photo_{index}{extension}"

    old_path = os.path.join(folder, file)
    new_path = os.path.join(folder, new_name)

    os.rename(old_path, new_path)

print("Files renamed successfully!")