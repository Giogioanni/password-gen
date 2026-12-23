import re
import secrets
import string
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, simpledialog

PASSWORDS_DIR = Path.home() / "password-gen"


def generate_password(length: int = 12, use_special: bool = True) -> str:
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if use_special:
        groups.append(string.punctuation)
    if length < len(groups):
        raise ValueError(f"Length must be at least {len(groups)}")

    chars = "".join(groups)
    # Try again until every type of character is included
    while True:
        password = "".join(secrets.choice(chars) for _ in range(length))
        if all(any(c in group for c in password) for group in groups):
            return password


def is_valid_label(label: str) -> bool:
    return re.fullmatch(r"\w[\w @.-]*", label) is not None


def prompt_and_save():
    root = tk.Tk()
    root.withdraw()

    label = simpledialog.askstring("Label", "Enter a label for your password:", parent=root)
    if not label or not label.strip():
        messagebox.showinfo("Cancelled", "No label entered. Exiting.", parent=root)
        return

    label = label.strip()
    if not is_valid_label(label):
        messagebox.showerror("Invalid label", "Start with a letter or number, and use only letters, numbers, spaces and _ - . @", parent=root)
        return

    file_path = PASSWORDS_DIR / f"{label}.txt"
    if file_path.exists() and not messagebox.askyesno("Already exists", f"You already have a password for '{label}'. Replace it?", default="no", parent=root):
        return

    length = simpledialog.askinteger("Length", "Password length:", initialvalue=12, minvalue=4, maxvalue=128, parent=root)
    if not length:
        messagebox.showinfo("Cancelled", "No length entered. Exiting.", parent=root)
        return

    use_special = messagebox.askyesno("Special Characters", "Include special characters?", parent=root)
    password = generate_password(length, use_special)

    PASSWORDS_DIR.mkdir(exist_ok=True)
    file_path.write_text(password)

    messagebox.showinfo("Saved", f"Password saved to {file_path}", parent=root)


if __name__ == "__main__":
    prompt_and_save()
