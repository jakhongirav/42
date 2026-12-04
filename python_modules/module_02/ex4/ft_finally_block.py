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


def water_plant(plant_name: str) -> None:
    if plant_name.istitle():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_error_types() -> None:
    print("=== Garden Watering System ===")
    print()

    print("Opening watering system")
    try:
        for plant in ("tomato", "lettuce", "carrots"):
            water_plant(plant.capitalize())
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print("Closing watering system\n")

    print("Opening watering system")
    try:
        for plant in ("Tomato", "lettuce", "carrots"):
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")
        print()
        print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    test_error_types()
