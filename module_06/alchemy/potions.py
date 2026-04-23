def healing_potion() -> str:
    from .elements import create_earth, create_air
    earth_result = create_earth()
    air_result = create_air()
    return (f"Healing potion brewed with '{earth_result}' "
            f"and '{air_result}'")


def strength_potion() -> str:
    from elements import create_water, create_fire
    fire_result = create_fire()
    water_result = create_water()
    return (f"Strength potion brewed with '{fire_result}' "
            f"and '{water_result}'")
