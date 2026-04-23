def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    from .light_validator import validate_ingredients
    ingredients = validate_ingredients(ingredients)
    res_list = ingredients.split("-")
    res = res_list[-1].strip()
    if res == "VALID":
        return f"Spell recorded: {spell_name} ({ingredients})"
    else:
        return f"Spell rejected: {spell_name} ({ingredients})"
