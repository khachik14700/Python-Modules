import ex1


def healing_family(factory: ex1.HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability")
    print("base:")
    first = factory.create_base()
    print(first.describe())
    print(first.attack())
    print(first.heal())
    print("evolved:")
    second = factory.create_evolved()
    print(second.describe())
    print(second.attack())
    print(second.heal())


def transform_family(factory: ex1.TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability")
    print("base:")
    first = factory.create_base()
    print(first.describe())
    print(first.attack())
    print(first.transform())
    print(first.attack())
    print(first.revert())
    print("evolved:")
    second = factory.create_evolved()
    print(second.describe())
    print(second.attack())
    print(second.transform())
    print(second.attack())
    print(second.revert())


if __name__ == "__main__":
    healing = ex1.HealingCreatureFactory()
    transform = ex1.TransformCreatureFactory()
    healing_family(healing)
    print()
    transform_family(transform)
