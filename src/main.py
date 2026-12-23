import secrets
import string
import subprocess
import sys
import tkinter as tk
from tkinter import ttk

SYMBOLS = "!@#$%^&*"
MIN_LENGTH = 5
MAX_LENGTH = 128

BACKGROUND = "#0f172a"
PANEL = "#1e293b"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
ACCENT = "#60a5fa"


def generate_password(length: int, groups: list[str]) -> str:
    if not groups:
        raise ValueError("Pick at least one type of character")
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}")

    chars = "".join(groups)
    # Try again until every chosen type is included
    while True:
        password = "".join(secrets.choice(chars) for _ in range(length))
        if all(any(c in group for c in password) for group in groups):
            return password


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Password Generator")
        self.root.configure(bg=BACKGROUND, padx=20, pady=20)
        self.root.resizable(False, False)
        self.set_style()

        self.password = tk.StringVar()
        self.message = tk.StringVar()
        self.length = tk.StringVar(value="15")
        self.options = {
            "A-Z": (string.ascii_uppercase, tk.BooleanVar(value=True)),
            "a-z": (string.ascii_lowercase, tk.BooleanVar(value=True)),
            "0-9": (string.digits, tk.BooleanVar(value=True)),
            SYMBOLS: (SYMBOLS, tk.BooleanVar(value=True)),
        }

        self.build_window()
        self.length.trace_add("write", self.refresh)
        self.refresh()

    def set_style(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(".", background=BACKGROUND, foreground=TEXT, font=("Segoe UI", 11))
        style.configure("Password.TLabel", background=PANEL, font=("Consolas", 16), padding=16)
        style.configure("Message.TLabel", foreground=MUTED, font=("Segoe UI", 9))
        style.configure("Credit.TLabel", foreground=MUTED, font=("Segoe UI", 8))
        style.configure("TButton", background=PANEL, padding=10, borderwidth=0)
        style.map("TButton", background=[("active", "#334155")], foreground=[("disabled", MUTED)])
        style.configure("Copy.TButton", background=ACCENT, foreground=BACKGROUND)
        style.map("Copy.TButton", background=[("disabled", PANEL), ("active", "#93c5fd")])
        style.configure("TCheckbutton", indicatorbackground=PANEL, indicatorforeground=ACCENT, indicatorsize=14)
        style.map("TCheckbutton", background=[("active", BACKGROUND)], indicatorbackground=[("selected", ACCENT)])
        style.configure("TSpinbox", fieldbackground=PANEL, background=PANEL, arrowcolor=TEXT, padding=6)

    def build_window(self):
        ttk.Label(self.root, textvariable=self.password, style="Password.TLabel", width=30, wraplength=370).grid(row=0, column=0, columnspan=4, sticky="ew")

        self.new_button = ttk.Button(self.root, text="New password", command=self.refresh)
        self.new_button.grid(row=1, column=0, columnspan=2, sticky="ew", pady=12, padx=(0, 6))
        self.copy_button = ttk.Button(self.root, text="Copy", style="Copy.TButton", command=self.copy)
        self.copy_button.grid(row=1, column=2, columnspan=2, sticky="ew", pady=12, padx=(6, 0))

        ttk.Label(self.root, text="Length").grid(row=2, column=0, sticky="w")
        ttk.Spinbox(self.root, textvariable=self.length, from_=MIN_LENGTH, to=MAX_LENGTH, width=6).grid(row=2, column=1, sticky="w")

        for column, (name, (_, checked)) in enumerate(self.options.items()):
            ttk.Checkbutton(self.root, text=name, variable=checked, command=self.refresh).grid(row=3, column=column, sticky="w", pady=12, padx=(0, 12))

        ttk.Label(self.root, textvariable=self.message, style="Message.TLabel").grid(row=4, column=0, columnspan=4, sticky="w")
        ttk.Label(self.root, text="Made by @Giogioanni", style="Credit.TLabel").grid(row=5, column=0, columnspan=4, sticky="e", pady=(12, 0))

    def refresh(self, *_):
        groups = [chars for chars, checked in self.options.values() if checked.get()]
        length = int(self.length.get()) if self.length.get().isdecimal() else 0

        try:
            self.password.set(generate_password(length, groups))
            self.message.set("Nothing is saved. Copy your password before closing.")
            self.copy_button.config(state="normal", text="Copy")
        except ValueError as error:
            self.password.set("")
            self.message.set(str(error))
            self.copy_button.config(state="disabled", text="Copy")

    def copy(self):
        if sys.platform == "win32":
            # Windows forgets tkinter's copy when the app closes, so use its own tool
            subprocess.run("clip", input=self.password.get(), text=True, check=True, creationflags=subprocess.CREATE_NO_WINDOW)
        else:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.password.get())
            self.root.update()
        self.copy_button.config(text="Copied!")


if __name__ == "__main__":
    App().root.mainloop()
