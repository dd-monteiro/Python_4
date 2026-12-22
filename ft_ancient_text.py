import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        file: typing.IO[str] = open(filename, 'r')
    except OSError as error:
        print(f"Error opening file '{filename}': {error}")
        return

    try:
        content = file.read()
        print("---\n")
        print(content, end="")
        print("\n\n---")
    except (OSError, UnicodeError) as error:
        print(f"Error reading file '{filename}': {error}")
    finally:
        file.close()
        print(f"File '{filename}' closed.")


if __name__ == "__main__":
    main()
