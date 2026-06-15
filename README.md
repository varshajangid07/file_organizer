# 🗂️ Automated Python File Organizer

An automated, lightweight Python script designed to instantly declutter your file system. It scans a target directory (like your chaotic Downloads folder) and automatically categorizes files into specific folders based on their extensions.

![Demonstration of Script](demo1.png)
![Demonstration of Script](demo2.png)

## 💡 Why I Built This
As a developer, my Downloads folder quickly becomes a dumping ground for PDFs, installers, zip files, and images. I built this tool to automate the tedious task of manual file management, ensuring a clean workspace with zero daily effort. It demonstrates practical knowledge of file system operations, error handling, and automation using Python.

## ✨ Features
* **Zero-Touch Organization:** Sorts files into distinct categories (Images, Documents, Videos, Archives, Installers).
* **Dynamic Folder Creation:** Automatically generates the necessary category folders if they do not already exist.
* **Non-Destructive Moving:** Safely moves files without overwriting existing data.
* **Highly Customizable:** Easily modify the `extensions_map` dictionary in the code to add your own custom file types and categories.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Libraries:** `os`, `shutil` (Standard Library - No external dependencies required)

## 🚀 Getting Started

These instructions will get you a copy of the script up and running on your local machine.
### Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/varshajangid07/file_organizer.git](https://github.com/varshajangid07/file_organizer.git)
   ```
2. **Navigate to the directory:**
   ```bash
   cd python-file-organizer
   ```
3. **Configure your target folder:**
   Open `organize.py` in any text editor and update the `folder_to_clean` variable to point to the directory you want to organize. 
   
   *Example for Windows:*
   ```python
   folder_to_clean = r"C:\Users\YourUsername\Downloads"
   ```

### Usage
Run the script directly from your terminal:
```bash
python organize.py
```
Watch your terminal output as it logs the movement of each file into its new, organized home!

---
*Created by Varsha jangid*.