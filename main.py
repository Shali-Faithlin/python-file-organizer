import os
import shutil

def organize_files(path):
    folders = {
        "Images": [".jpg", ".jpeg", ".png"],
        "Documents": [".txt"],
        "PDFs": [".pdf"],
        "Word": [".docx"],
    }

    for folder in list(folders.keys()) + ["Others"]:
        os.makedirs(os.path.join(path, folder), exist_ok=True)

    counts = {folder: 0 for folder in list(folders.keys()) + ["Others"]}

    for name in os.listdir(path):
        source = os.path.join(path, name)

        if os.path.isfile(source):
            extension = os.path.splitext(name)[1].lower()
            destination = "Others"

            for folder, extensions in folders.items():
                if extension in extensions:
                    destination = folder
                    break

            target = os.path.join(path, destination, name)
            shutil.move(source, target)
            counts[destination] += 1

    print("\nOrganization completed!")

    for folder, total in counts.items():
        print(folder, ":", total)


if __name__ == "__main__":
    folder_path = input("Enter folder path to organize: ")
    if os.path.isdir(folder_path):
        organize_files(folder_path)
    else:
        print("Invalid folder path!")