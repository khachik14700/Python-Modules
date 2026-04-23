from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    if not callable(spell1) or not callable(spell2):
        raise ValueError("Both spells must be callable")

    def combined(target: str, power: int) -> tuple:
        res1 = spell1(target, power)
        res2 = spell2(target, power)
        return (res1, res2)
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    if not callable(base_spell):
        raise ValueError("Base spells must be callable")

    def amplified(target: str, power: int) -> str:
        new_power = power * multiplier
        return base_spell(target, new_power)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    if not callable(condition) or not callable(spell):
        raise ValueError("Condition and spell must be callable")

    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        else:
            return "Spell fizzled"
    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    if not all(callable(spell) for spell in spells):
        raise ValueError("All spells must be callable")

    def sequence(target: str, power: int) -> list:
        result = []
        for spell in spells:
            result.append(spell(target, power))
        return result
    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def condition(target: str, power: int) -> bool:
    if power > 10:
        return True
    return False


if __name__ == "__main__":
    print("\nTesting spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(combined("Dragon", 10))
    print()
    print("Testing power amplifier...")
    powered = power_amplifier(fireball, 3)
    print(powered("Dragon", 10))
    print()
    print("Testing conditional caster...")
    casted = conditional_caster(condition, fireball)
    print(casted("Dragon", 5))
    print()
    print("Testing spell sequence...")
    spelled = spell_sequence([fireball, heal])
    print(spelled("Dragon", 10))
    print()
