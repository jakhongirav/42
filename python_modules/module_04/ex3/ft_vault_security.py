def secure_archive(name: str, action: str = "r", content: str = "") -> tuple[bool, str]:
    read_content: str = ""

    if action == "r":
        try:
            with open(name, action) as file:
                read_content = file.read()
                return (True, read_content)
        except OSError as e:
            return (False, str(e))
    elif action == "w" and content:
        try:
            with open(name, action) as file:
                file.write(content)
                return (True, "Content successfully written to a new file:")
        except OSError as e:
            return (False, str(e))

    return (False, "not supported action")


def ft_vault_security() -> None:
    res: tuple[bool, str]
    print("=== Cyber Archives Security ===")
    print()

    print("Using 'secure_archive' to read from a nonexistent file:")
    res = secure_archive("/not/existing/file")
    print(res)
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    res = secure_archive("/etc/master.passwd")
    print(res)
    print()

    print("Using 'secure_archive' to read from a regular file:")
    res = secure_archive("ancient_fragment.txt")
    print(res)
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    res = secure_archive("test.txt", "w", res[1])
    print(res)


if __name__ == "__main__":
    ft_vault_security()
