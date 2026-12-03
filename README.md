# Morse Translator

A terminal-based Morse code translator written in Python. It converts English letters and numbers to Morse code and converts Morse code back to text.

The application provides an interactive menu and requires no third-party packages.

## Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Input Format](#input-format)
- [Examples](#examples)
- [Error Handling](#error-handling)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## Features

- Text-to-Morse conversion
- Morse-to-text conversion
- Support for A–Z letters
- Support for 0–9 numbers
- Interactive terminal menu
- Automatic lowercase-to-uppercase conversion
- `/` support for separating Morse code words
- Standardization of common dot and dash look-alike characters
- Clear warnings for unsupported characters or Morse codes
- Handling of empty input
- Graceful exit with `Ctrl+C` or the exit menu

## Requirements

- Python 3
- No external libraries or packages required

Check your Python version with:

```bash
python --version
```

Or:

```bash
python3 --version
```

## Installation

### Option 1: Clone the repository

```bash
git clone https://github.com/yasincetin-it/MorseTranslator.git
cd MorseTranslator
```

### Option 2: Download manually

1. Open the repository page on GitHub.
2. Click **Code**.
3. Select **Download ZIP**.
4. Extract the ZIP file.
5. Open a terminal inside the extracted folder.

## Usage

Start the program from the project folder:

```bash
python MorseTranslator.py
```

If `python` does not work on your system, try:

```bash
python3 MorseTranslator.py
```

The program displays a banner. Press **Enter** to open the menu:

```text
Text To Morse(1)
Morse To Text(2)
Exit(3)
Please enter your choice:
```

- Enter `1` to convert text to Morse code.
- Enter `2` to convert Morse code to text.
- Enter `3` to close the application.

After each translation, the program asks whether you want to continue. Enter `y` to continue or `n` to exit.

## Input Format

### Text to Morse

Enter normal text, for example:

```text
Hello world 123
```

The converter uses one space between Morse characters and `/` between words. Lowercase letters are converted to uppercase before translation.

### Morse to Text

Separate Morse letters with spaces and words with `/`:

```text
.... . .-.. .-.. --- / .-- --- .-. .-.. -..
```

The following look-alike symbols are normalized automatically:

| Character | Converted to |
|-----------|--------------|
| `–` | `-` |
| `—` | `-` |
| `−` | `-` |
| `_` | `-` |
| `·` | `.` |
| `•` | `.` |

## Examples

### Text to Morse

Input:

```text
HELLO
```

Output:

```text
.... . .-.. .-.. ---
```

### Multiple Words

Input:

```text
HELLO WORLD
```

Output:

```text
.... . .-.. .-.. --- / .-- --- .-. .-.. -..
```

### Morse to Text

Input:

```text
... --- ... / .---- .---- ..---
```

Output:

```text
SOS 112
```

### Unsupported Character

Input:

```text
HELLO@
```

The `@` character is not included in the supported Morse dictionary, so it is marked as `<?>`. The application also displays a warning with the number of unsupported characters.

## Error Handling

The program handles:

- Empty text input
- Empty Morse code input
- Unsupported text characters
- Unsupported Morse codes
- Invalid menu selections
- Invalid continue selections
- Keyboard interruption
- Unexpected end of input

If you press `Ctrl+C` or the input ends unexpectedly, the program displays a goodbye message.

## How It Works

The project uses two dictionaries:

- `MORSE_DICT` maps letters and numbers to Morse code.
- `REVERSE_MORSE_DICT` maps Morse code back to letters and numbers.

For text-to-Morse translation, the input is converted to uppercase, split into words, and each supported character is looked up in `MORSE_DICT`. For Morse-to-text translation, look-alike dot and dash characters are normalized first, then each code is looked up in `REVERSE_MORSE_DICT`. Unsupported values are displayed as `<?>`.

## Project Structure

```text
MorseTranslator/
├── MorseTranslator.py
├── README.md
└── LICENSE
```

- `MorseTranslator.py` — Contains the Morse dictionaries and application logic
- `README.md` — Project documentation
- `LICENSE` — Software license information

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new branch:

```bash
git checkout -b feature/new-feature
```

3. Make your changes.
4. Commit the changes:

```bash
git commit -m "Add new feature"
```

5. Push the branch:

```bash
git push origin feature/new-feature
```

6. Open a pull request.

## License

This project is licensed under the [MIT License](LICENSE).

## Author

Created by [@yasincetin-it](https://github.com/yasincetin-it).
