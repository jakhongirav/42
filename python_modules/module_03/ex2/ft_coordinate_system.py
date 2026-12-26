import math


def get_player_position() -> tuple[float, float, float]:
    while True:
        user_input: str = input("Enter new coordinates as floats in format 'x,y,z': ")
        stash: list[str] = user_input.split(",")
        if len(stash) != 3:
            print("Invalid syntax")
            continue
        try:
            x: float = float(stash[0])
            y: float = float(stash[1])
            z: float = float(stash[2])
            return (x, y, z)
        except ValueError as e:
            print(f"Error on parameter {str(e).split(':')[-1].strip()}: {e}")


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")

    first: tuple[float, float, float] = get_player_position()
    print(f"Got a first tuple: {first}")
    x1, y1, z1 = first
    print(f"it includes: X = {x1}, Y = {y1}, Z = {z1}")
    dist_to_center = math.sqrt((x1 - 0.0) ** 2 + (y1 - 0.0) ** 2 + (z1 - 0.0) ** 2)
    print(f"Distance to center: {round(dist_to_center, 4)}")

    print("Get a second set of coordinates")
    second: tuple[float, float, float] = get_player_position()
    x2, y2, z2 = second
    dist_to_sec = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    print(f"Distance between the 2 sets of coordinates: {round(dist_to_sec, 4)}")


if __name__ == "__main__":
    ft_coordinate_system()
