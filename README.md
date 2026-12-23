# Password Generator

A simple Python tool to generate secure, random passwords and save them to a file based on user labeling, making for a quick and easy way to save passwords.

## Features

- Customizable password length
- Option to include/exclude special characters
- Always includes lowercase, uppercase and a number
- GUI prompts for label and password settings
- Saves password to a `.txt` file named after your label
- Asks before replacing a saved password
- No external dependencies

## Download (Windows)

1. Download `PasswordGenerator.exe` from the [latest release](https://github.com/Giogioanni/password-gen/releases/latest).
2. Double-click it and follow the prompts.

Windows may show a "Windows protected your PC" message because the app isn't signed. Click **More info**, then **Run anyway**.

## Run with Python (Windows, Mac, Linux)

You need Python 3 with tkinter, which most installs include.

```bash
git clone https://github.com/Giogioanni/password-gen.git
cd password-gen
python src/main.py
```

## Where passwords are saved

In a `password-gen` folder inside your home folder, as `<label>.txt`.

These are plain text files, so anyone who can open them can read your passwords. A password manager is safer for important accounts.

## Testing

Run unit tests:

```bash
python -m unittest tests/test_password.py
```

## License

MIT