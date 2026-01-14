import os

def clean_temp_files(folder_name):
    if not os.path.exists(folder_name):
        print("No temp folder found. Skipping cleanup.")
        return

    for file in os.listdir(folder_name):
        file_path = os.path.join(folder_name, file)
        if os.path.isfile(file_path):
            os.remove(file_path)

    print("Temporary files cleaned.")
