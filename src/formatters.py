def bold_text(text):
    """Returns the text wrapped in bold formatting for the terminal."""
    return f"\033[1m{text}\033[0m"

def print_header(title):
    """Prints a styled header for the console."""
    line = "=" * len(title)
    print(bold_text(line))
    print(bold_text(title.upper()))
    print(bold_text(line))