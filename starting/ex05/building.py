import sys


def arg_count(text: str) -> dict:
    """Count upper, lower, punctuation, space and digit characters."""

    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    counts = {
        "upper letters": 0,
        "lower letters": 0,
        "punctuation marks": 0,
        "spaces": 0,
        "digits": 0,
    }

    for c in text:
        if c.isupper():
            counts["upper letters"] += 1
        elif c.islower():
            counts["lower letters"] += 1
        elif c in punctuation:
            counts["punctuation marks"] += 1
        elif c.isspace():
            counts["spaces"] += 1
        elif c.isdigit():
            counts["digits"] += 1
    return counts


def ask_input() -> str:
    """Prompt the user for text, keeping the newline. Ctrl+D is safe."""

    print("What is the text to count?")
    return sys.stdin.readline()


def main():
    """Read text from one argument or stdin and print its character stats."""

    try:
        args = len(sys.argv)
        assert args <= 2, "more than one argument is provided"
        if args == 1 or sys.argv[1] == "":
            text = ask_input()
        else:
            text = sys.argv[1]
        print(f"The text contains {len(text)} characters:")
        for name, value in arg_count(text).items():
            print(f"{value} {name}")
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
