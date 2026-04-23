import ex0
import ex1
import ex2


def run_tournament(opponents: list[tuple[ex0.CreatureFactory,
                                         ex2.BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]
            creature1 = factory1.create_base()
            creature2 = factory2.create_base()
            print("\n* Battle *")
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")
            try:
                action1 = strategy1.act(creature1)
                action2 = strategy2.act(creature2)
                for action in action1:
                    print(action)
                for action in action2:
                    print(action)
            except ex2.InvalidStrategy as er:
                print(f"Battle error, aborting tournament: {er}")
                return


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    opponents = [(ex0.FlameFactory(), ex2.NormalStrategy()),
                 (ex1.HealingCreatureFactory(), ex2.DefensiveStrategy())]
    run_tournament(opponents)

    print()
    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    opponents_1 = [(ex0.FlameFactory(), ex2.AggressiveStrategy()),
                   (ex1.HealingCreatureFactory(), ex2.DefensiveStrategy())]
    run_tournament(opponents_1)

    print()
    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    opponents_2 = [(ex0.AquaFactory(), ex2.NormalStrategy()),
                   (ex1.HealingCreatureFactory(), ex2.DefensiveStrategy()),
                   (ex1.TransformCreatureFactory(), ex2.AggressiveStrategy())]
    run_tournament(opponents_2)
