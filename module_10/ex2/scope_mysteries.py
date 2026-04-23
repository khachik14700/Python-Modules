from collections.abc import Callable


def mage_counter() -> Callable:
    count = 0

    def clouser_func() -> int:
        nonlocal count
        count += 1
        return count
    return clouser_func


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power

    def accumulator(amount: int) -> int:
        nonlocal total_power
        total_power += amount
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:

    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value: int) -> None:
        memory[key] = value

    def recall(key: str) -> str | int:
        if key in memory:
            return memory[key]
        else:
            return "Memory not found"
    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")
    print()
    print("Testing spell accumulator...")
    calcul = spell_accumulator(100)
    print(f"Base 100, add 20: {calcul(20)}")
    print(f"Base 100, add 30: {calcul(30)}")
    print()
    print("Testing enchantment factory...")
    factory = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(factory("Sword"))
    print(frozen("Shield"))
    print()
    print("Testing memory vault...")
    memory = memory_vault()
    print("Store 'secret' = 42")
    memory["store"]("secret", 42)
    print(f"Recall 'secret': {memory['recall']('secret')}")
    print(f"Recall 'unknown': {memory['recall']('unknown')}")
