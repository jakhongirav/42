class GardenError(Exception):
    def __init__(self, msg: str = "Unknown GardenError") -> None:
        super().__init__(msg)


class PlantError(GardenError):
    def __init__(self, msg: str = "Unknown PlantError") -> None:
        super().__init__(msg)


class WaterError(GardenError):
    def __init__(self, msg: str = "Unknown WaterError") -> None:
        super().__init__(msg)


def check_plant(status: bool) -> None:
    if not status:
        raise PlantError()


def check_water(status: int) -> None:
    if status < 5:
        raise WaterError()


def test_error_types() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()

    print("Testing PlantError...")
    try:
        check_plant(False)
    except PlantError:
        print("Caught PlantError: The tomato plant is wilting!")

    print()

    print("Testing WaterError...")
    try:
        check_water(4)
    except WaterError:
        print("Caught WaterError: Not enough water in the tank!")

    print()

    print("Testing catching all garden errors...")
    try:
        check_plant(False)
    except GardenError:
        print("Caught GardenError: The tomato plant is wilting!")
    try:
        check_water(4)
    except GardenError:
        print("Caught GardenError: Not enough water in the tank!")

    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_error_types()
