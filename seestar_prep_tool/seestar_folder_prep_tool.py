import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess
import sys

def organize_files(base_path):
    # Create target folders if they don't exist
    lights_folder = os.path.join(base_path, "Lights")
    jpegs_folder = os.path.join(base_path, "Jpegs")

    os.makedirs(lights_folder, exist_ok=True)
    os.makedirs(jpegs_folder, exist_ok=True)

    moved_fit = 0
    moved_jpg = 0
    deleted_thn = 0

    # Iterate over files in the folder
    for filename in os.listdir(base_path):
        file_path = os.path.join(base_path, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        name_lower = filename.lower()

        # Handle .fit (and .fits) files
        if name_lower.endswith(".fit") or name_lower.endswith(".fits"):
            shutil.move(file_path, os.path.join(lights_folder, filename))
            moved_fit += 1

        # Handle .jpg files
        elif name_lower.endswith(".jpg") or name_lower.endswith(".jpeg"):
            if name_lower.endswith("_thn.jpg") or name_lower.endswith("_thn.jpeg"):
                os.remove(file_path)
                deleted_thn += 1
            else:
                shutil.move(file_path, os.path.join(jpegs_folder, filename))
                moved_jpg += 1

    return moved_fit, moved_jpg, deleted_thn, lights_folder, jpegs_folder


def find_subfolders(base_path):
    """Return all directories whose names end with '_sub'."""
    subfolders = []
    if os.path.basename(base_path).lower().endswith("_sub"):
        subfolders.append(base_path)

    for root, dirs, _ in os.walk(base_path):
        for d in dirs:
            if d.lower().endswith("_sub"):
                subfolders.append(os.path.join(root, d))

    return sorted(set(subfolders))


def open_folder(path):
    """Open a folder in the system’s file explorer."""
    try:
        if sys.platform == "win32":
            os.startfile(path)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception as e:
        messagebox.showerror("Open Folder", f"Couldn't open folder:\n{path}\n\n{e}")

def main():
    root = tk.Tk()
    root.withdraw()  # Hide main window

    while True:
        messagebox.showinfo(
            "Select Folder",
            "Please select the folder that contains the date/model folders, or select a folder whose name ends with _sub."
        )
        folder_selected = filedialog.askdirectory(title="Select your image folder")

        if not folder_selected:
            # User cancelled
            break

        try:
            subfolders = find_subfolders(folder_selected)
            if subfolders:
                folders_to_process = subfolders
            else:
                folders_to_process = [folder_selected]

            total_fit = 0
            total_jpg = 0
            total_thn = 0
            processed_targets = []

            for folder in folders_to_process:
                moved_fit, moved_jpg, deleted_thn, lights_folder, jpegs_folder = organize_files(folder)
                total_fit += moved_fit
                total_jpg += moved_jpg
                total_thn += deleted_thn
                processed_targets.append(folder)
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")
            # Ask whether to try another folder
            try_again = messagebox.askyesno("Try Another?", "Would you like to choose another folder?")
            if not try_again:
                break
            else:
                continue

        summary = (
            f"Done organizing:\n\n"
            f"• Moved FIT/FITS: {total_fit}\n"
            f"• Moved JPEGs:   {total_jpg}\n"
            f"• Deleted *_thn: {total_thn}\n\n"
            f"Processed {len(processed_targets)} folder(s).\n"
            f"Base folder:\n{folder_selected}"
        )
        messagebox.showinfo("Organization Complete", summary)

        if len(processed_targets) == 1:
            if total_fit > 0:
                if messagebox.askyesno("Open Lights Folder?", "Open the 'Lights' folder now?"):
                    open_folder(lights_folder)
            if total_jpg > 0:
                if messagebox.askyesno("Open Jpegs Folder?", "Open the 'Jpegs' folder now?"):
                    open_folder(jpegs_folder)
        else:
            if messagebox.askyesno("Open Folder?", "Open the selected base folder now?"):
                open_folder(folder_selected)

        # Ask to process another folder
        again = messagebox.askyesno("Process Another Folder", "Would you like to organize another folder?")
        if not again:
            break

if __name__ == "__main__":
    main()
