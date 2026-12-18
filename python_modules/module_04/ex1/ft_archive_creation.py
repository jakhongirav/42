import sys
from typing import IO


def ft_archive_creation() -> None:
    argv: list[str] = sys.argv
    argc: int = len(argv)
    file: IO[str] | None = None
    content: str = ""
    transform: str = ""
    name: str = ""

    if argc != 2:
        print(f"Usage: {argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{argv[1]}'")
    try:
        file = open(argv[1], "r")
        content = file.read()
        print("---\n")
        print(content)
        print("---")
    except OSError as e:
        print(f"Error opening file '{argv[1]}': {e}")
    finally:
        if file is not None:
            file.close()
            file = None
            print(f"File '{argv[1]}' closed.\n")

    if content:
        for c in content:
            if c == "\n":
                transform += "#"
            transform += c
        if not content.endswith("\n"):
            transform += "#"

        print("Transform data:")
        print("---\n")
        print(transform)
        print("---")

    if content and transform:
        name = input("Enter new file name (or empty): ")
        if name.strip():
            try:
                file = open(name, "w")
                print(f"Saving data to '{name}'")
                file.write(transform)
                print(f"Data saved in file '{name}'.")
            except OSError as e:
                print(f"Error opening file '{name}': {e}")
            finally:
                if file is not None:
                    file.close()
                    file = None
                    print(f"File '{name}' closed.\n")
        else:
            print("Not saving data.")


if __name__ == "__main__":
    ft_archive_creation()
