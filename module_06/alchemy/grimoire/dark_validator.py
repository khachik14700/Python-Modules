from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    valids = dark_spell_allowed_ingredients()
    ret = ingredients
    ingredients = ingredients.lower()
    for key in valids:
        if key in ingredients:
            return ret + " - VALID"
    return ret + " - INVALID"
