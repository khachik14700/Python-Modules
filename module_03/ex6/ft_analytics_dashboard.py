if __name__ == "__main__":
    players = [
            {"name": "alice", "score": 2300, "active": True,
             "achievement": {
                             "first_kill", "level_10", "treasure_hunter",
                             "speed_demon"
                            },
             "region": "north"},
            {"name": "charlie", "score": 2100, "active": True,
             "achievement": {
                             "first_kill", "level_10",
                             "boss_slayer", "collector"
                            },
             "region": "east"},
            {"name": "diana", "score": 2050, "active": False,
             "achievement": {
                             "level_10", "treasure_hunter",
                             "boss_slayer"
                             },
             "region": "central"},
            {"name": "bob", "score": 1600, "active": True,
             "achievement": {
                             "speed_demon", "perfectionist"
                             },
             "region": "south"}
            ]

    print("=== Game Analytics Dashboard ===\n")
    print("=== List Comprehension Examples ===")

    high_score = [player["name"] for player in players
                  if (player["score"] > 2000)]
    print(f"High scorers (>2000): {high_score}")
    doubled = [player["score"] * 2 for player in players]
    print(f"Scores doubled: {doubled}")
    active = [player["name"] for player in players if player["active"]]
    print(f"Active players: {active}")

    print("\n=== Dict Comprehension Examples ===")
    dic = {player["name"]: player["score"] for player in players}
    print(f"Player scores: {dic}")
    categorys = ["high", "medium", "low"]
    rating = {category: len([
              player for player in players
              if (
                  (category == "high" and player["score"] > 2000) or
                  (category == "medium" and player["score"] > 1000
                   and player["score"] <= 2000) or
                  (category == "low" and player["score"] <= 1000)
                  )
              ])
              for category in categorys
              }
    print(f"Score categories: {rating}")
    count = {player["name"]: len(player["achievement"]) for player in players}
    print(f"Achievement counts: {count}")

    print("\n=== Set Comprehension Examples ===")
    names_set = set(player["name"] for player in players)
    print(f"Unique players: {names_set}")
    unique_ach = set(ach for player in players
                     for ach in player["achievement"])
    print(f"Unique achievements: {unique_ach}")
    regions = set(player["region"] for player in players if player["active"])
    print(f"Active regions: {regions}")

    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(players)}")
    print(f"Total unique achievements: {len(unique_ach)}")
    print(f"Average score: {((sum(doubled) / 2) / len(players)):.1f}")
    max_player = max(players,
                     key=lambda player: player["score"])
    print(f"Top performer: {max_player['name']} "
          f"({max_player['score']} points, "
          f"{len(max_player['achievement'])} achievements)")
