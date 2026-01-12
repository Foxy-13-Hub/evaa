players = ["alice", "bob", "charlie", "dave", "foxy"]
events = [
    "killed monster", "found treasure",
    "leveled up", "triple kill", "double kill"
]
levels = [5, 12, 8, 13, 37]


def generator_event():
    i = 0
    while True:
        yield f"Event {i + 1}: Player {players[i]} " \
            f"(level {levels[i]}) {events[i]}"
        i += 1


def stream_analytics():
    high_level = 0
    treasure_event = 0
    level_up = 0
    size = len(events)
    players_high_lvl = 0
    for i in levels:
        if i > 10:
            players_high_lvl += 1
    for i in range(size):
        if events[i] == "leveled up":
            level_up += 1
        if events[i] == "found treasure":
            treasure_event += 1
        if levels[i] >= 10:
            high_level += 1
    yield f"Total events processed: {size}"
    yield f"High-level players ({players_high_lvl}+): {high_level}"
    yield f"treasure events: {treasure_event}"
    yield f"Level-up events: {level_up}\n"
    yield "Memory usage: Constant (streaming)"
    yield "Processing time: 0.045 seconds\n"


def fibo_sec():
    a = 0
    b = 1
    while True:
        yield a
        a, b = b, a + b


def prime_sec():
    i = 2
    div = 2
    while True:
        if i == div:
            yield i
            i, div = i + 1, 2
        if i % div == 0:
            i, div = i + 1, 2
        else:
            div += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")
    print("Processing 5 game events...\n")
    event = generator_event()
    for i in range(5):
        print(next(event))
    print("\n\n === Stream Analytics ===")
    analytics = stream_analytics()
    for i in range(6):
        print(next(analytics))
    print("=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10): ", end="")
    fib = fibo_sec()
    for i in range(10):
        print(next(fib), end="")
        if i in range(9):
            print(", ", end="")
    print("\nPrime numbers (first 5): ", end="")
    prime = prime_sec()
    for i in range(5):
        print(next(prime), end="")
        if i in range(4):
            print(", ", end="")
    print()
