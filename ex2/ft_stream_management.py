import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>", file=sys.stderr)
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file: typing.IO[str] = open(filename, 'r')
    except OSError as error:
        print(f"[STDERR] Error opening file '{filename}': "
              f"{error}", file=sys.stderr)
        return

    try:
        content = file.read()
        print("---\n")
        print(content, end="")
        print("\n\n---")
    except (OSError, UnicodeError) as error:
        print(f"[STDERR] Error reading file: {error}", file=sys.stderr)
        return
    finally:
        try:
            file.close()
            print(f"File '{filename}' closed.")
        except OSError as error:
            print(f"[STDERR] Error closing file: '{error}'", file=sys.stderr)

    new_content: str = content.replace("\n", "#\n")

    if content and not content.endswith("\n"):
        new_content += "#"

    print("\nTransform data:")
    print("---\n")
    print(new_content, end="")
    print("\n\n---")

    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    try:
        new_filename = sys.stdin.readline().rstrip("\n")
    except (OSError, UnicodeError) as error:
        print(f"[STDERR] Error reading input: {error}", file=sys.stderr)
        return

    if new_filename != "":
        print(f"Saving data to '{new_filename}'")

        try:
            new_file: typing.IO[str] = open(new_filename, "w")
        except (OSError, ValueError) as error:
            print(f"[STDERR] Error opening file '{new_filename}': "
                  f"{error}", file=sys.stderr)
            print("Data not saved.")
            return

        saved = False

        try:
            new_file.write(new_content)
            saved = True
        except (OSError, UnicodeError) as error:
            print(f"[STDERR] Error saving file: {error}",
                  file=sys.stderr)
        finally:
            try:
                new_file.close()
            except OSError as error:
                saved = False
                print(f"[STDERR] Error closing file: {error}",
                      file=sys.stderr)

        if saved:
            print(f"Data saved in file '{new_filename}'.")
        else:
            print("Data not saved.")
    else:
        print("Not saving data.")


if __name__ == "__main__":
    main()
