SEPARATOR_LINE = "-" * 30
UNKNOWN_MARKER = "<?>"
WORD_SEPARATOR = "/"

MORSE_DICT = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
}

REVERSE_MORSE_DICT = {code: char for char, code in MORSE_DICT.items()}

DASH_LOOKALIKES = "\u2013\u2014\u2212_"
DOT_LOOKALIKES = "\u00b7\u2022"

BANNER = r"""
      __  __  ___  ____  ____  _____   _____ ____      _    _   _ ____  _        _  _____ ___  ____
     |  \/  |/ _ \|  _ \/ ___|| ____| |_   _|  _ \    / \  | \ | / ___|| |      / \|_   _/ _ \|  _ \
     | |\/| | | | | |_) \___ \|  _|     | | | |_) |  / _ \ |  \| \___ \| |     / _ \ | || | | | |_) |
     | |  | | |_| |  _ < ___) | |___    | | |  _ <  / ___ \| |\  |___) | |___ / ___ \| || |_| |  _ <
     |_|  |_|\___/|_| \_\____/|_____|   |_| |_| \_\/_/   \_\_| \_|____/|_____/_/   \_\_| \___/|_| \_\ V1.0
    ======================================================================================================
      Welcome, user! Ready to decode dots & dashes?  made by @yasincetin-it (GitHub)
    ======================================================================================================
    """

MENU_PROMPT = (
    f"{SEPARATOR_LINE}\n"
    "Text To Morse(1)\n"
    "Morse To Text(2)\n"
    "Exit(3)\n"
    f"{SEPARATOR_LINE}\n"
    "Please enter your choice: "
)


def encode_text(text):
    unknown_count = 0
    encoded_words = []

    for word in text.upper().split():
        encoded_letters = []
        for char in word:
            if char in MORSE_DICT:
                encoded_letters.append(MORSE_DICT[char])
            else:
                encoded_letters.append(UNKNOWN_MARKER)
                unknown_count += 1
        encoded_words.append(" ".join(encoded_letters))

    return f" {WORD_SEPARATOR} ".join(encoded_words), unknown_count


def normalize_morse(raw_morse):
    for symbol in DASH_LOOKALIKES:
        raw_morse = raw_morse.replace(symbol, "-")
    for symbol in DOT_LOOKALIKES:
        raw_morse = raw_morse.replace(symbol, ".")
    return raw_morse


def decode_morse(morse):
    unknown_count = 0
    decoded_words = []

    for word_codes in normalize_morse(morse).split(WORD_SEPARATOR):
        codes = word_codes.split()
        if not codes:
            continue

        decoded_letters = []
        for code in codes:
            if code in REVERSE_MORSE_DICT:
                decoded_letters.append(REVERSE_MORSE_DICT[code])
            else:
                decoded_letters.append(UNKNOWN_MARKER)
                unknown_count += 1
        decoded_words.append("".join(decoded_letters))

    return " ".join(decoded_words), unknown_count


def format_result(result, unknown_count, unknown_label):
    message = f"{SEPARATOR_LINE}\nResult: {result}"
    if unknown_count:
        message += (
            f"\n---Warning: {unknown_count} {unknown_label} could not be "
            f"translated and marked as {UNKNOWN_MARKER}---"
        )
    return message


def run_text_to_morse():
    user_input = input(f"{SEPARATOR_LINE}\nPlease enter your text: ")
    if not user_input.strip():
        return "---Input is empty. Please enter some text---"

    morse, unknown_count = encode_text(user_input)
    return format_result(morse, unknown_count, "character(s)")


def run_morse_to_text():
    user_input = input(
        f"{SEPARATOR_LINE}\n"
        "(Use a space between letters and / between words)\n"
        "Please enter your morse code: "
    )
    if not user_input.strip():
        return "---Input is empty. Please enter some morse code---"

    text, unknown_count = decode_morse(user_input)
    return format_result(text, unknown_count, "code(s)")


def ask_to_continue():
    while True:
        answer = input(
            f"{SEPARATOR_LINE}\nDo you want to continue?(y/n): "
        ).strip().upper()
        if answer == "Y":
            return True
        if answer == "N":
            return False
        print("---Please enter a valid choice---")


def run_menu_loop():
    while True:
        choice = input(MENU_PROMPT).strip()

        if choice == "1":
            print(run_text_to_morse())
        elif choice == "2":
            print(run_morse_to_text())
        elif choice == "3":
            break
        else:
            print("---Please enter a valid choice---")
            continue

        if not ask_to_continue():
            break


def morse_translator():
    print(BANNER)
    input("Press enter to menu: ")
    run_menu_loop()


def main():
    try:
        morse_translator()
    except (KeyboardInterrupt, EOFError):
        print("\n---Goodbye!---")


if __name__ == "__main__":
    main()
