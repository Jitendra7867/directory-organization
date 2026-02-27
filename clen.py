import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# ============================
# LOGIC (Same as before)
# ============================

EXTENSIONS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".heic"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Software": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".iso"],
    "Videos": [".mp4", ".mkv", ".flv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".aac"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"]
}

def get_unique_path(destination_folder, filename):
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    destination_path = os.path.join(destination_folder, new_filename)
    while os.path.exists(destination_path):
        new_filename = f"{base}_{counter}{ext}"
        destination_path = os.path.join(destination_folder, new_filename)
        counter += 1
    return destination_path

def start_cleaning():
    target_dir = path_entry.get()
    
    if not target_dir:
        messagebox.showerror("Error", "Please select a folder first!")
        return
        
    if not os.path.exists(target_dir):
        messagebox.showerror("Error", "Folder does not exist!")
        return

    files_moved = 0
    status_label.config(text="Scanning files...", fg="blue")
    root.update()

    try:
        for filename in os.listdir(target_dir):
            file_path = os.path.join(target_dir, filename)

            if os.path.isdir(file_path):
                continue

            _, extension = os.path.splitext(filename)
            extension = extension.lower()

            if not extension:
                continue

            moved = False
            
            # Check Categories
            for folder_name, ext_list in EXTENSIONS.items():
                if extension in ext_list:
                    dest_folder = os.path.join(target_dir, folder_name)
                    os.makedirs(dest_folder, exist_ok=True)
                    final_path = get_unique_path(dest_folder, filename)
                    shutil.move(file_path, final_path)
                    moved = True
                    files_moved += 1
                    break
            
            # Misc
            if not moved:
                misc_folder = os.path.join(target_dir, "Misc")
                os.makedirs(misc_folder, exist_ok=True)
                final_path = get_unique_path(misc_folder, filename)
                shutil.move(file_path, final_path)
                files_moved += 1
    
        status_label.config(text=f"Success! Organized {files_moved} files.", fg="green")
        messagebox.showinfo("Done", "Files organized successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def browse_folder():
    folder_selected = filedialog.askdirectory()
    path_entry.delete(0, tk.END)
    path_entry.insert(0, folder_selected)

# ============================
# GUI SETUP
# ============================

root = tk.Tk()
root.title("File Organizer Pro")
root.geometry("500x250")
root.resizable(False, False)

# Heading
title_label = tk.Label(root, text="Desktop File Organizer", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Input Area
frame = tk.Frame(root)
frame.pack(pady=10)

path_entry = tk.Entry(frame, width=40, font=("Arial", 10))
path_entry.pack(side=tk.LEFT, padx=5)

browse_btn = tk.Button(frame, text="Browse", command=browse_folder, bg="#ddd")
browse_btn.pack(side=tk.LEFT)

# Action Button
clean_btn = tk.Button(root, text="ORGANIZE NOW", command=start_cleaning, 
                      bg="#28a745", fg="white", font=("Arial", 12, "bold"), padx=20, pady=5)
clean_btn.pack(pady=20)

# Status
status_label = tk.Label(root, text="Ready to clean.", font=("Arial", 10))
status_label.pack()

root.mainloop()