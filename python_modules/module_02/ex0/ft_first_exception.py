def input_temperature(s: str) -> int:
    return int(s)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    for test in ("25", "abc"):
        print(f"Input data is '{test}'")

        try:
            temp: int = input_temperature(test)
            print(f"Temperature is now {temp}°C\n")
        except ValueError:
            print(
                f"Caught input_temperature error: invalid literal for int() with base10: {test}\n"
            )

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
