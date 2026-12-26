import sys


def ft_command_quest() -> None:
    print("=== Command Quest ===")

    args: list[str] = sys.argv
    program_name = sys.argv[0]
    argc: int = len(sys.argv)

    print(f"Program name: {program_name}")
    if argc == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {argc - 1}")
        for i in range(1, argc):
            print(f"Argument: {i}: {args[i]}")

    print(f"Total arguments: {argc}")


if __name__ == "__main__":
    ft_command_quest()
