import random

ACHIEVEMENTS: list[str] = ["Crafting Genius", "Strategist", "World Savior",
                           "Survivor", "Master Explorer", "Treasure Hunter",
                           "Unstoppable", "First Steps", "Collector Supreme",
                           "Untouchable", "Sharp Mind", "Boss Slayer",
                           "Hidden Path Finder", "Perfect Combo",
                           "Speed Runner", "Night Owl", "Lucky Streak",
                           "Iron Will", "Puzzle Master", "Lone Wolf"]


def gen_player_achievements() -> set[str]:
    return set(random.sample(ACHIEVEMENTS, random.randint(5, 18)))


def print_players(players: list[tuple[str, set[str]]]) -> None:
    for player, achievements in players:
        print(f"Player {player}: {achievements}")


def print_only(players: list[tuple[str, set[str]]]) -> None:
    for name, achievements in players:
        others: set[str] = set()
        for other, feats in players:
            if other == name:
                continue
            others = others.union(feats)
        print(f"Only {name} has: {achievements.difference(others)}")


def print_missing(players: list[tuple[str, set[str]]]) -> None:
    for player, achievements in players:
        print(f"{player} is missing: "
              f"{set(ACHIEVEMENTS).difference(achievements)}")


if __name__ == "__main__":
    players: list[tuple[str, set[str]]] = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements())
    ]

    distinct: set[str] = set()
    for _, achievements in players:
        distinct = distinct.union(achievements)

    common: set[str] = set(ACHIEVEMENTS)
    for _, achievements in players:
        common = common.intersection(achievements)

    print("=== Achievement Tracker System ===")
    print("")
    print_players(players)
    print("")
    print(f"All distinct achievements: {distinct}")
    print("")
    print(f"Common achievements: {common}")
    print("")
    print_only(players)
    print("")
    print_missing(players)
