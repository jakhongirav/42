import sys
from typing import IO


def ft_stream_management() -> None:
    argv: list[str] = sys.argv
    argc: int = len(argv)
    file: IO[str] | None = None
    content: str = ""
    transform: str = ""
    name: str = ""

    if argc != 2:
        sys.stdout.write(f"Usage: {argv[0]} <file>")
        return

    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    sys.stdout.write(f"Accessing file '{argv[1]}'\n")
    try:
        file = open(argv[1], "r")
        content = file.read()
        sys.stdout.write("---\n\n")
        sys.stdout.write(content)
        sys.stdout.write("\n---\n")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{argv[1]}': {e}\n")
    finally:
        if file is not None:
            file.close()
            file = None
            sys.stdout.write(f"File '{argv[1]}' closed.\n")

    if content:
        for c in content:
            if c == "\n":
                transform += "#"
            transform += c
        if not content.endswith("\n"):
            transform += "#"

        sys.stdout.write("\nTransform data:\n")
        sys.stdout.write("---\n\n")
        sys.stdout.write(transform)
        sys.stdout.write("\n---\n")

    if content and transform:
        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        name = sys.stdin.readline().rstrip("\n")
        sys.stdout.write(f"Saving data to '{name}'\n")
        if name.strip().rstrip("\n"):
            try:
                file = open(name, "w")
                file.write(transform)
                sys.stdout.write(f"Data saved in file '{name}'.\n")
            except OSError as e:
                sys.stderr.write(f"[STDERR] Error opening file '{name}': {e}\n")
                sys.stdout.write("Data is not saved.\n")
            finally:
                if file is not None:
                    file.close()
                    file = None
                    sys.stdout.write(f"File '{name}' closed.\n")
        else:
            sys.stdout.write("Not saving data.\n")


if __name__ == "__main__":
    ft_stream_management()
