from functools import reduce, partial, lru_cache, singledispatch
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if len(spells) == 0:
        return 0
    operations: dict[str, Callable[[int, int],
                     int]] = {"add": operator.add, "multiply": operator.mul,
                              "max": max, "min": min}
    if operation not in operations:
        raise ValueError("Unknown operation")
    res = reduce(operations[operation], spells)
    return res


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    func1 = partial(base_enchantment, 50, "fire")
    func2 = partial(base_enchantment, 50, "ice")
    func3 = partial(base_enchantment, 50, "lightning")
    return {"fire": func1,
            "ice": func2,
            "lightning": func3}


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if (n == 0):
        return 0
    elif (n == 1):
        return 1
    else:
        return memoized_fibonacci(n-1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatch(spell: Any) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register(list)
    def _(spell: list) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatch


def testing(power: int, element: str, target: str) -> str:
    return f"{element} enchantment with {power} power on {target}"


if __name__ == "__main__":
    print("\nTesting spell reducer...")
    spells = [10, 40, 50]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print()
    print("Testing memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print()
    print("Testing spell dispatcher...")
    dispetcher = spell_dispatcher()
    print(dispetcher(42))
    print(dispetcher("fireball"))
    print(dispetcher([1, 5, 6]))
    print(dispetcher({"new": "hello"}))
    print()
    print("Testing partial enchanter...")
    funcs = partial_enchanter(testing)
    print(funcs["fire"]("Dragon"))
    print(funcs["ice"]("Dragon"))
    print(funcs["lightning"]("Dragon"))
