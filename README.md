# Password Generator

A simple Python tool to generate secure, random passwords and save them to a file based on user labeling, making for a quick and easy way to save passwords.

## Features

- Customizable password length
- Option to include/exclude special characters
- GUI prompts for label and password settings
- Saves password to a `.txt` file named after your label
- No external dependencies

## Usage

Run the program:

```bash
python src/main.py
```

Follow the prompts to enter a label and password settings.  
Your password will be saved to `<label>.txt`.

## Testing

Run unit tests:

```bash
python -m unittest tests/test_password.py
```

## License

MIT