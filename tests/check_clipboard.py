import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import main


def read_clipboard():
    command = ["powershell", "-NoProfile", "-Command", "Get-Clipboard"]
    reader = subprocess.Popen(command, stdout=subprocess.PIPE, text=True)
    while reader.poll() is None:
        if app.running:
            app.root.update()
    return reader.stdout.read().strip()


app = main.App()
app.running = True
password = app.password.get()
app.copy()
while_open = read_clipboard() == password

app.root.destroy()
app.running = False
after_closing = read_clipboard() == password

print("Copied while open:", while_open)
print("Still copied after closing:", after_closing)
sys.exit(not (while_open and after_closing))
