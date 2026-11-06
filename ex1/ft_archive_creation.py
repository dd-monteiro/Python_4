import sys
import typing

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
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

    new_content = ""

    for char in content:
        if char == "\n":
            new_content += "#\n"
        else:
            new_content += char

    if content != "" and content[-1] != "\n":
        new_content += "#"

    print("\nTransform data:")
    print("---\n")
    print(new_content, end="")
    print("\n\n---")

    new_filename = input("Enter new file name (or empty):")

    if new_filename != "":
        new_file: typing.Optional[typing.IO[str]] = None
        saved = False

        try:
            new_file = open(new_filename, "w")
            new_file.write(new_content)
            print(f"Saving data to '{new_filename}'")
            saved = True
        except OSError as error:
            print(f"Error saving file: {error}")
        finally:
            if new_file is not None:
                try:
                    new_file.close()
                except OSError as error:
                    saved = False
                    print(f"Error closing file: '{error}'", file=sys.stderr)

        if saved:
            print(f"Data saved in file '{new_filename}'")
    else:
        print("Not saving data.")

if __name__ == "__main__":
    main()
