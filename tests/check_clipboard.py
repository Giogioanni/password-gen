import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import main

app = main.App()
password = app.password.get()
app.copy()
app.root.destroy()

result = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Clipboard"], capture_output=True, text=True)
still_copied = result.stdout.strip() == password
print("Still copied after closing:", still_copied)
sys.exit(not still_copied)
