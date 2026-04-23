import ex0


def fabric_func(fabric: ex0.CreatureFactory) -> None:
    print("Testing factory")
    first = fabric.create_base()
    second = fabric.create_evolved()
    print(first.describe())
    print(first.attack())
    print(second.describe())
    print(second.attack())


def battle_func(fabric_1: ex0.CreatureFactory,
                fabric_2: ex0.CreatureFactory) -> None:
    print("Testing battle")
    first = fabric_1.create_base()
    second = fabric_2.create_base()
    print(first.describe())
    print(" vs.")
    print(second.describe())
    print(" fight!")
    print(first.attack())
    print(second.attack())


if __name__ == "__main__":
    flame = ex0.FlameFactory()
    aqua = ex0.AquaFactory()
    fabric_func(flame)
    print()
    fabric_func(aqua)
    print()
    battle_func(flame, aqua)
