import os
import shutil

# --- Configuration ---
# 1. Set the path to the folder you want to clean. 
# IMPORTANT: Replace 'YourUsername' with your actual computer username!
# The 'r' before the string tells Python to treat backslashes as normal text.
folder_to_clean = r"C:\Users\YourUsername\Downloads"

# 2. Define the rules: Which extensions go to which folders?
# You can add or remove extensions as needed.
extensions_map = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".tar.gz", ".7z"],
    "Installers": [".exe", ".msi", ".dmg"]
}

def organize_folder():
    print(f"Scanning folder: {folder_to_clean}...\n")

    # 3. Create the destination folders if they don't already exist
    for folder_name in extensions_map.keys():
        folder_path = os.path.join(folder_to_clean, folder_name)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

    # 4. Look at every item in the folder
    for filename in os.listdir(folder_to_clean):
        file_path = os.path.join(folder_to_clean, filename)

        # Skip folders; we only want to move actual files
        if os.path.isfile(file_path):
            
            # Split the filename from its extension (e.g., 'resume' and '.pdf')
            _, file_extension = os.path.splitext(filename)
            file_extension = file_extension.lower() # make it lowercase to avoid errors

            # 5. Match the extension to a category and move it
            moved = False
            for folder_name, extensions in extensions_map.items():
                if file_extension in extensions:
                    destination_path = os.path.join(folder_to_clean, folder_name, filename)
                    
                    try:
                        # Move the file
                        shutil.move(file_path, destination_path)
                        print(f"Moved: {filename} --> {folder_name}")
                        moved = True
                        break # Stop searching categories once we found a match
                    except Exception as e:
                        print(f"Error moving {filename}: {e}")
            
            if not moved:
                pass # If the file extension isn't in our list, just leave it alone

    print("\nOrganization complete!")

# Run the function
if __name__ == "__main__":
    organize_folder()