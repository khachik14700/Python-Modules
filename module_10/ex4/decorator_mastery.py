import time
from functools import wraps
from collections.abc import Callable
from typing import Any


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return res
    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            else:
                power = args[0]
            if power < min_power:
                return "Insufficient power for this spell"
            res = func(*args, **kwargs)
            return res
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    res = func(*args, **kwargs)
                    return res
                except Exception:
                    if attempt != max_attempts:
                        print(f"Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
                    else:
                        return (f"Spell casting failed after "
                                f"{max_attempts} attempts")
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3:
            for char in name:
                if char != " " and not char.isalpha():
                    return False
            return True
        return False

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball() -> str:
    return " Fireball cast!"


@retry_spell(3)
def tester() -> Any:
    raise ValueError("retry")


@retry_spell(3)
def tester_2() -> Any:
    return "Waaaaaaagh spelled !"


if __name__ == "__main__":
    print("Testing spell timer...")
    res = fireball()
    print(f"Result: {res}")
    print()
    print("Testing retrying spell...")
    print(tester())
    print(tester_2())
    print()
    print("Testing MageGuild...")
    obj = MageGuild()
    print(obj.validate_mage_name("hh "))
    print(obj.validate_mage_name("hh3"))
    print(obj.cast_spell("Lightning", power=15))
    print(obj.cast_spell("Lightning", power=5))
