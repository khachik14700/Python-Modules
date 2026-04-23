import time
import typing


def gen_players(times: int) -> typing.Generator:
    names = ["alice", "bob", "charlie"]
    for i in range(1, times + 1):
        name = names[(i - 1) % 3]
        level = (i * 3) % 20

        if i % 5 == 0:
            happened = "leveled up"
        elif i % 3 == 0:
            happened = "found treasure"
        else:
            happened = "killed monster"

        yield (name, level, happened)


def fib(count: int) -> typing.Generator:
    first = 0
    second = 1
    for i in range(count):
        if (i == 0):
            yield first
        elif i == 1:
            yield second
        else:
            next_i = first + second
            first = second
            second = next_i
            yield next_i


def is_prime(number: int) -> bool:
    for i in range(2, number//2 + 1):
        if number % i == 0:
            return False
    return True


def prime(count: int) -> typing.Generator:
    k = 1
    for i in range(count):
        k += 1
        while not is_prime(k):
            k += 1
        yield k


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")

    print("Processing 1000 game events...\n")
    start = time.time()
    event_number = 1
    total_events = 1000
    high_level = 0
    tr_events = 0
    lv_events = 0
    for player in gen_players(total_events):
        print(f"Event {event_number}: Player "
              f"{player[0]} (level {player[1]}) {player[2]}")
        if player[1] > 10:
            high_level += 1
        if player[2] == "found treasure":
            tr_events += 1
        elif player[2] == "leveled up":
            lv_events += 1
        event_number += 1

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {total_events}")
    print(f"High-level players (10+): {high_level}")
    print(f"Treasure events: {tr_events}")
    print(f"Level-up events: {lv_events}")

    print("\nMemory usage: Constant (streaming)")
    end = time.time()
    print(f"Processing time: {(end - start):.3f} seconds")

    print("\n=== Generator Demonstration ===")
    print(f"Fibonacci sequence (first 10): "
          f"{', '.join(str(x) for x in fib(10))}")
    print(f"Prime numbers (first 5): {', '.join(str(x) for x in prime(5))}")
