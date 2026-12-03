def input_temperature(s: str) -> int:
    temp: int = int(s)
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    elif temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")

    for test in ("25", "abc", "100", "-50"):
        print(f"Input data is '{test}'")

        # trying if not raising error
        try:
            temp: int = input_temperature(test)
            print(f"Temperature is now {temp}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
