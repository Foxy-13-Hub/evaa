if __name__ == "__main__":
    print("=== Achivement Tracker System ===\n")
    pl_alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    pl_bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    pl_charlie = {
        "level_10", "treasure_hunter", "boss_slayer",
        "speed_demon", "perfectionist"
    }
    print("Player alice achievments:", pl_alice)
    print("Player bob achievments:", pl_bob)
    print("Player cherlie achievments:", pl_charlie)
    print("\n=== Achievments Analytics ===")
    unique_ach = pl_alice.union(pl_bob, pl_charlie)
    print("All unique Achievement:", unique_ach)
    print(f"Total unique achievments: {len(unique_ach)}\n")
    common_ach = pl_alice.intersection(pl_bob, pl_charlie)
    print(f"Common to all players: {common_ach}")
    a = unique_ach.difference(pl_alice)
    b = unique_ach.difference(pl_bob)
    c = unique_ach.difference(pl_charlie)
    d = a.intersection(b)
    e = a.intersection(c)
    f = b.intersection(c)
    print(f"Rare achievements (1 player): {e.union(d, f)}\n")
    print("Alice vs bob common:", pl_alice.intersection(pl_bob))
    print("Alice unique", pl_alice.difference(pl_bob))
    print("bob unique", pl_bob.difference(pl_alice))
    print("Alice vs charlie:", pl_alice.intersection(pl_charlie))
    print("Alice unique", pl_alice.difference(pl_charlie))
    print("charlie unique", pl_charlie.difference(pl_alice))
    print("bob vs charlie:", pl_bob.intersection(pl_charlie))
    print("bob unique", pl_bob.difference(pl_charlie))
    print("charlie unique", pl_charlie.difference(pl_bob))
