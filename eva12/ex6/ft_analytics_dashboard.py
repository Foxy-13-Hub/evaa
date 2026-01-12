def list_comprehension(students):
    print("=== List Comprehension Examples ===")
    high_score = [name for name, sc, _, _, _ in students if sc > 2000]
    print("High scores (>2000):", high_score)
    sc_double = [sc + sc for _, sc, _, _, _ in students]
    print("Scores doubled:", sc_double)
    active_player = [name for name, _, _, _, sign in students if sign == 1]
    print("Active players:", active_player)


def dict_comprehension(students):
    print("\n=== Dict Comprehension Examples ===")
    score_player = {name: sc for name, sc, _, _, _ in students}
    print("Player scores:", score_player)
    high = 0
    medium = 0
    low = 0
    for _, sc, _, _, _ in students:
        if sc >= 2300:
            high += 1
        elif 2000 <= sc < 2300:
            medium += 1
        else:
            low += 1
    score_catg = {"high": high, "medium": medium, "low": low}
    print("Score categories:", score_catg)
    achievement_count = {name: len(name) for name, _, _, _, _ in students}
    print("Achievement counts:", achievement_count)


def set_comprehension(students):
    print("\n=== Set Comprehension Examples ===")
    unique_players = {name for name, _, _, _, _ in students}
    print("Unique players:", unique_players)
    unique_achiev = {achievement for _, _, _, achievement, _ in students}
    print("Unique achievements:", unique_achiev)
    active_regions = {reg for _, _, reg, _, sign in students if sign == 1}
    print("Active regions:", active_regions)


def combined_analysis(students):
    print("\n=== Combined Analysis ===")
    unique_players = {name for name, _, _, _, _ in students}
    print("Total players:", len(unique_players))
    unique_achiev = {achiev for _, _, _, achiev, _ in students}
    print("Total unique achievement:", len(unique_achiev))
    scores = [score for _, score, _, _, _ in students]
    total_scores = 0
    for nb in scores:
        total_scores += nb
    print("Average score:", total_scores / len(scores))
    name_top, num, _, _, _ = students[0]
    for name, sc, _, _, _ in students:
        if sc > num:
            num = sc
            name_top = name
    print(f"Top performer: {name_top} ({max(scores)} points, 1 achievements)")


if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===\n")
    students = [
        ("alice", 2300, "north", "level_10", 1),
        ("bob", 1800, "east", "first_kill", 1),
        ("charlie", 2150, "central", "boss_slayer", 1),
        ("diana", 2050, "west", "boss_slayer", 0)
    ]
    list_comprehension(students)
    dict_comprehension(students)
    set_comprehension(students)
    combined_analysis(students)
