import random


def gen_player_achievements() -> set:
    list_ms: list[str] = [
        "Crafting Genius",
        "Strategist",
        "World Savior",
        "Speed Runner",
        "Survivor",
        "Master Explorer",
        "Treasure Hunter",
        "Unstoppable",
        "First Steps",
        "Collector Supreme",
        "Untouchable",
        "Sharp Mind",
        "Boss Slayer",
    ]

    r: int = random.randint(5, 10)
    achievement_set: set[str] = set(random.sample(list_ms, r))
    return achievement_set


def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===\n")

    players: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    t_p: int = len(players)
    p_a: list[set[str]] = list(set())
    for p in players:
        p_a.append(gen_player_achievements())

    for both in range(t_p):
        print(f"Player {players[both]}: {p_a[both]}")

    all_achievements: set[str] = set().union(*p_a)
    print(f"\nAll distinct achievements: {all_achievements}")

    common_acs: set[str] = set.intersection(*p_a)
    print(f"\nCommon achievements: {common_acs}\n")

    for both in range(t_p):
        print(
            f"Only {players[both]} has: {
                p_a[both].difference(*(p_a[:both] + p_a[both + 1 :]))
            }"
        )

    print()

    for both in range(t_p):
        print(f"{players[both]} is missing: {all_achievements - p_a[both]}")


if __name__ == "__main__":
    ft_achievement_tracker()
