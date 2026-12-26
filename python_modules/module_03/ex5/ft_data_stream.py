import random
from collections.abc import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    names: list[str] = [
        "bob",
        "alice",
        "dylan",
        "charlie",
        "tom",
        "hardy",
        "timotee",
        "Selena",
        "Zendeya",
        "holland",
        "harry",
        "potter",
        "leo",
        "cristian",
    ]
    actions: list[str] = [
        "eat",
        "sleep",
        "run",
        "grab",
        "move",
        "swim",
        "climb",
        "release",
        "use",
        "help",
        "train",
        "watch",
        "dream",
    ]

    while True:
        yield (random.choice(names), random.choice(actions))


def consume_event(
    events: list[tuple[str, str]],
) -> Generator[tuple[str, str], None, None]:
    if not events:
        return
    while len(events) > 0:
        event: tuple[str, str] = random.choice(events)
        events.remove(event)
        yield event


def ft_data_stream() -> None:
    gen_obj: Generator[tuple[str, str], None, None] = gen_event()
    for i in range(1000):
        gen: tuple[str, str] = next(gen_obj)
        print(f"Event {i}: Player {gen[0]} did action {gen[1]}")

    gen_list: list[tuple[str, str]] = []
    for i in range(10):
        gen_list.append(next(gen_obj))

    print(f"Built list of {len(gen_list)} events: {gen_list}")
    for e in consume_event(gen_list):
        print(f"Got event from list: {e}")
        print(f"Remains in list {gen_list}")


if __name__ == "__main__":
    ft_data_stream()
