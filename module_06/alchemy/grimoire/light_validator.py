def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    valids = light_spell_allowed_ingredients()
    ret = ingredients
    ingredients = ingredients.lower()
    for key in valids:
        if key in ingredients:
            return ret + " - VALID"
    return ret + " - INVALID"
