class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow_count: int = 0
            self.show_count: int = 0
            self.age_count: int = 0

        def show_stats(self) -> None:
            print(
                f"Stats: {self.grow_count} grow, "
                f"{self.age_count} age, {self.show_count} show"
            )

    def __init__(
        self, name: str, height: float, days: int, growth_rate: float = 0.8
    ) -> None:
        self.name: str = name
        self._height: float = 0.0
        self._days: int = 0
        self._growth_rate: float = growth_rate
        self._stats: Plant.Stats = self.Stats()

        if height < 0:
            print(f"{self.name.capitalize()}: Error, height can't be negative")
        else:
            self._height = height
        if days < 0:
            print(f"{self.name.capitalize()}: Error, age can't be negative")
        else:
            self._days = days

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self._height}cm, {self._days} days old")
        self._stats.show_count += 1

    def grow(self) -> None:
        self._height = round(self._height + self._growth_rate, 1)
        self._stats.grow_count += 1

    def age(self, days: int = 1) -> None:
        self._days += days
        self._stats.age_count += 1

    def get_height(self) -> float:
        return self._height

    def set_height(self, new_height: float) -> None:
        if new_height < 0.0:
            print(f"{self.name.capitalize()}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = new_height
        print(f"Height updated: {self._height}cm")

    def get_age(self) -> int:
        return self._days

    def set_age(self, new_days: int) -> None:
        if new_days < 0:
            print(f"{self.name.capitalize()}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._days = new_days
        print(f"Age updated: {self._days} days")

    def show_stats(self) -> None:
        self._stats.show_stats()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def gen_anonym(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        color: str,
        growth_rate: float = 8.0,
        is_blooming: bool = False,
    ) -> None:
        super().__init__(name, height, days, growth_rate)
        self._color: str = color
        self.is_blooming: bool = is_blooming

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self.is_blooming:
            print(f" {self.name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self.name.capitalize()} has not bloomed yet")

    def bloom(self) -> None:
        self.is_blooming = True

    def grow(self) -> None:
        super().grow()

    def show_stats(self) -> None:
        super().show_stats()


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        trunk_diameter: float,
        growth_rate: float = 0.8,
    ) -> None:
        super().__init__(name, height, days, growth_rate)
        self._trunk_diameter: float = 0.0
        self.shade_count: int = 0
        if trunk_diameter < 0:
            print("Error, trunk_diameter can't be negative")
        else:
            self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        self.shade_count += 1
        print(
            f"Tree {self.name.capitalize()} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide."
        )

    def show_stats(self) -> None:
        super().show_stats()
        print(f" {self.shade_count} shade")


class Seed(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        color: str,
        growth_rate: float = 1.5,
        is_blooming: bool = False,
    ):
        super().__init__(name, height, days, growth_rate)
        self.is_blooming = is_blooming
        self._color = color
        self.seeds: int = 0

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self.is_blooming:
            print(f" {self.name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self.name.capitalize()} has not bloomed yet")
        print(f" Seeds: {self.seeds}")

    def bloom(self) -> None:
        self.is_blooming = True

    def age(self, days: int = 1) -> None:
        super().age(days)

    def grow(self, seed: int = 0, rate: int = 1) -> None:
        self.seeds += seed
        for i in range(rate):
            super().grow()

    def show_stats(self) -> None:
        super().show_stats()


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name.capitalize()}]")
    plant.show_stats()


def ft_garden_analytics() -> None:
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}\n")

    print("=== Flower")
    flower: Flower = Flower("rose", 15.0, 10, "red")
    flower.show()
    display_stats(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    display_stats(flower)

    print("\n=== Tree")
    tree: Tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    display_stats(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    display_stats(tree)

    print("\n=== Seed")
    seed: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.bloom()
    seed.age(20)
    seed.grow(42, 20)
    seed.show()
    display_stats(seed)

    print("\n=== Anonymous")
    unknown: Plant = Plant.gen_anonym()
    unknown.show()
    display_stats(unknown)


if __name__ == "__main__":
    ft_garden_analytics()
