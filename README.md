# 🗂️ File Automation Script

This Python script automatically organizes files in a given directory into subfolders based on their file extensions.  
For example, all `.pdf` files are moved into a folder named **PDF_FILES**, `.jpg` files into **JPG_FILES**, and so on.

---

## 🚀 Features
- Automatically scans the target directory.  
- Creates folders dynamically based on file extensions.  
- Moves each file into its respective folder.  
- Skips folders and files without extensions.  
- Handles errors gracefully with exception handling.

---

## 🧠 How It Works
1. The script iterates through all files in the given directory.  
2. It identifies each file’s extension (e.g., `.txt`, `.jpg`).  
3. It creates a folder like `TXT_FILES` or `JPG_FILES` if it doesn’t already exist.  
4. The file is moved into the corresponding folder.  
5. Finally, a summary is printed in the console.

---

## 🛠️ Requirements
- Python 3.x  
- Standard Libraries: `os`, `shutil`

*(No extra installations are required.)*

---

## 📁 Directory Example

Before running:
```
c:\File-Automation
│
├── report.pdf
├── notes.txt
├── photo.jpg
└── script.py
```

After running:
```
c:\File-Automation
│
├── PDF_FILES
│   └── report.pdf
│
├── TXT_FILES
│   └── notes.txt
│
├── JPG_FILES
│   └── photo.jpg
│
└── script.py
```

---

## ▶️ Usage

1. **Set your target folder path** in the code:
   ```python
   TARGET_DIR = "c:\\File-Automation"
   ```

2. **Run the script**:
   ```bash
   python file_automation.py
   ```

3. Watch your directory get neatly organized!

---

## ⚠️ Notes
- Make sure you have permission to modify files in the target directory.  
- Files without extensions will be ignored.  
- The script skips directories and itself to prevent accidental movement.

---

## 🧩 Example Output
```
Starting organization in: c:\File-Automation
Created folder: PDF_FILES
Moved: report.pdf -> PDF_FILES
Created folder: TXT_FILES
Moved: notes.txt -> TXT_FILES
File organization complete!
```
