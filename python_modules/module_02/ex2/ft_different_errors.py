def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 2 / 0
    elif operation_number == 2:
        open("/not/existent/file")
    elif operation_number == 3:
        _ = "hey" + 2
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for test in range(5):
        print(f"Testing operation {test}...")

        # trying turning string to integer, if not raising error
        try:
            garden_operations(test)
            print("Operations completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_error_types()
