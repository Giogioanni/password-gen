# Password Generator

A simple app that generates secure, random passwords you can copy with one click.

## Features

- Copy button, so you can paste the password where you need it
- Password length from 5 to 128
- Choose uppercase, lowercase, numbers and symbols
- Always includes at least one of each type you choose
- Nothing is saved to your computer
- No external dependencies

## Download (Windows)

1. Download `PasswordGenerator.zip` from the [latest release](https://github.com/Giogioanni/password-gen/releases/latest).
2. Right-click it and choose **Extract All**.
3. Open the `PasswordGenerator` folder and double-click `PasswordGenerator.exe`.
4. Pick your options and click **Copy**.

Keep `PasswordGenerator.exe` in its folder, because it needs the files next to it.

Windows may show a "Windows protected your PC" message because the app isn't signed. Click **More info**, then **Run anyway**.

## Run with Python (Windows, Mac, Linux)

You need Python 3 with tkinter, which most installs include.

```bash
git clone https://github.com/Giogioanni/password-gen.git
cd password-gen
python src/main.py
```

## Testing

Run unit tests:

```bash
python -m unittest tests/test_password.py
```

## License

MIT