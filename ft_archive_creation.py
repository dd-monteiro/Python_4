import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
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
        print(f"Error reading file: {error}")
        return
    finally:
        try:
            file.close()
            print(f"File '{filename}' closed.")
        except OSError as error:
            print(f"Error closing file: '{error}'")

    new_content: str = content.replace("\n", "#\n")

    if content and not content.endswith("\n"):
        new_content += "#"

    print("\nTransform data:")
    print("---\n")
    print(new_content, end="")
    print("\n\n---")

    try:
        new_filename = input("Enter new file name (or empty): ")
    except EOFError:
        print("\nError: Not saving data.")
        return

    if new_filename != "":
        try:
            new_file: typing.IO[str] = open(new_filename, "w")
        except (OSError, ValueError) as error:
            print(f"Error saving file: {error}")
            return

        saved = False

        try:
            print(f"Saving data to '{new_filename}'")
            new_file.write(new_content)
            saved = True
        except (OSError, UnicodeError) as error:
            print(f"Error saving file: {error}")
        finally:
            try:
                new_file.close()
            except OSError as error:
                saved = False
                print(f"Error closing file: '{error}'")

        if saved:
            print(f"Data saved in file '{new_filename}'")
        else:
            print("Data not saved.")
    else:
        print("Not saving data.")


if __name__ == "__main__":
    main()
