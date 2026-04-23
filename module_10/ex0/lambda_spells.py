def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda artifact: artifact["power"],
                  reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    if (len(mages) == 0):
        return {"max_power": 0,
                "min_power": 0,
                "avg_power": 0}

    return {"max_power": max(mages, key=lambda mage: mage["power"])["power"],
            "min_power": min(mages, key=lambda mage: mage["power"])["power"],
            "avg_power": round(sum(mage["power"] for mage in mages) /
                               len(mages), 2)}


if __name__ == "__main__":
    print("Testing artifact sorter...")
    artifacts = [{"name": "Crystal Orb", "power": 85, "type": "new"},
                 {"name": "Fire Staff", "power": 92, "type": "new"}]
    sorted_artifacts = artifact_sorter(artifacts)
    print(f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']} "
          f"power) comes before {sorted_artifacts[1]['name']} "
          f"({sorted_artifacts[1]['power']} power)")

    print("\nTesting spell transformer...")
    mages = ['fireball', 'heal', 'shield']
    transformed_mages = spell_transformer(mages)
    for mage in transformed_mages:
        print(mage, end=" ")
    print()

    print("Testing power filter...")
    mags = [{"name": "Crystal Orb", "power": 85, "element": "new"},
            {"name": "Fire Staff", "power": 92, "element": "new"}]
    filtered = power_filter(mags, 89)
    print(filtered)
    print()

    print("Testing mage stats...")
    stats = mage_stats(mags)
    print(stats)
