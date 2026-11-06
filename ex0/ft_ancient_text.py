import sys
import typing

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    
    filename = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Acessing file '{filename}'")

    file: typing.Optional[typing.IO[str]] = None
    try:
        file = open(filename, 'r')
    except OSError as error:
        print(f"Error opening file '{filename}': {error}")
        return
    
    try:
        content = file.read()
        print("---\n")
        print(content, end="")
        print("\n\n---")
    finally:
        if file is not None:
            file.close()
            print(f"File '{filename}' closed.")


if __name__ == "__main__":
    main()
