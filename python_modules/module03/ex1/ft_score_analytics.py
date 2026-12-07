import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")

    scores: int
    args: list[int] = []
    argc: int = len(sys.argv)
    for i in range(1, argc):
        try:
            args.append(int(sys.argv[i]))
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
    scores = len(args)
    if scores == 0:
        print(f"No scores provided. Usage: python3 {sys.argv[0]} <score1> <score2> ...")
    else:
        print(f"Scores processed: {args}")
        print(f"Total players: {scores}")
        print(f"Total score: {sum(args)}")
        print(f"Average score: {sum(args) / scores}")
        print(f"High score: {max(args)}")
        print(f"Low score: {min(args)}")
        print(f"Score range: {max(args) - min(args)}")


if __name__ == "__main__":
    ft_score_analytics()
