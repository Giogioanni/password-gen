import random
import string
import tkinter as tk
from tkinter import simpledialog, messagebox
import os

def generate_password(length: int = 12, use_special: bool = True) -> str:
    chars = string.ascii_letters + string.digits
    if use_special:
        chars += string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

def prompt_and_save():
    # Ensure passwords directory exists
    passwords_dir = os.path.join(os.path.dirname(__file__), '..', 'passwords')
    os.makedirs(passwords_dir, exist_ok=True)

    root = tk.Tk()
    root.withdraw()  # Hide main window


    label = simpledialog.askstring("Label", "Enter a label for your password:", parent=root)
    if not label:
        messagebox.showinfo("Cancelled", "No label entered. Exiting.", parent=root)
        return

    length = simpledialog.askinteger("Length", "Password length:", initialvalue=12, minvalue=4, maxvalue=128, parent=root)
    if not length:
        messagebox.showinfo("Cancelled", "No length entered. Exiting.", parent=root)
        return

    use_special = messagebox.askyesno("Special Characters", "Include special characters?", parent=root)
    password = generate_password(length, use_special)

    file_path = os.path.join(passwords_dir, f"{label}.txt")
    with open(file_path, "w") as f:
        f.write(password)

    messagebox.showinfo("Saved", f"Password saved to {file_path}", parent=root)

if __name__ == "__main__":
    prompt_and_save()