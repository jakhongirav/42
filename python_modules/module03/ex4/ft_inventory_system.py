import sys


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    argv: list[str] = sys.argv

    inventory: dict[str, int] = {}
    for arg in argv[1:]:
        parts: list[str] = arg.split(":", 1)
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
            continue

        try:
            inventory[parts[0]] = int(parts[1])
        except ValueError as e:
            print(f"Quantity error for '{parts[0]}': {e}")
            continue

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")

    total: int = sum(inventory.values())
    items_len: int = len(inventory)
    print(f"Total quantity of the {items_len} items: {total}")

    if items_len > 0:
        for key in inventory:
            percentage: float = 0.0
            if total > 0:
                percentage = round((inventory[key] / total) * 100, 1)
            print(f"Item {key} represents {percentage}%")

        items_keys: list[str] = list(inventory.keys())
        most_item: str = items_keys[0]
        least_item: str = items_keys[0]

        for key in items_keys[1:]:
            if inventory[most_item] < inventory[key]:
                most_item = key
            if inventory[least_item] > inventory[key]:
                least_item = key

        print(f"Item most abundant: {most_item} with quantity {inventory[most_item]}")
        print(
            f"Item least abundant: {least_item} with quantity {inventory[least_item]}"
        )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
