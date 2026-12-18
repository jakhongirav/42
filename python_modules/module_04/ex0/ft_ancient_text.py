import sys
from typing import IO


def ft_ancient_text() -> None:
    argv: list[str] = sys.argv
    argc: int = len(argv)
    file: IO[str] | None = None
    content: str = ""

    if argc != 2:
        print(f"Usage: {argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{argv[1]}'")
    try:
        file = open(argv[1], "r")
        content = file.read()
        print("---\n")
        print(content)
        print("\n---")
    except OSError as e:
        print(f"Error opening file '{argv[1]}': {e}")
    finally:
        if file is not None:
            file.close()
            print(f"File '{argv[1]}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
