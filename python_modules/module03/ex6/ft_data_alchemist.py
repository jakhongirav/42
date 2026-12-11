import random


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===\n")

    players: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    print(f"Initial list of players: {players}")

    cap_players: list[str] = [player.capitalize() for player in players]
    print(f"New list with all names Capitalized: {cap_players}")

    cap_only: list[str] = [
        player for player in players if player == player.capitalize()
    ]
    print(f"New list with capitalized names only: {cap_only}")

    scores: dict[str, int] = {player: random.randint(1, 1000) for player in cap_players}
    print(f"\nScore dict: {scores}")

    score_average: float = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {score_average}")

    high_scores: dict[str, int] = {
        player: value for player, value in scores.items() if value > score_average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    ft_data_alchemist()
