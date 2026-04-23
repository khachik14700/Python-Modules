class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def plant_operations() -> None:
    raise PlantError("The tomato plant is wilting!")


def water_operations() -> None:
    raise WaterError("Not enough water in the tank!")


def test_error_types() -> None:
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        plant_operations()
    except PlantError as er:
        print("Caught PlantError:", er)

    print("\nTesting WaterError...")
    try:
        water_operations()
    except WaterError as er:
        print("Caught WaterError:", er)

    print("\nTesting catching all garden errors...")
    try:
        plant_operations()
    except GardenError as er:
        print("Caught a garden error:", er)
    try:
        water_operations()
    except GardenError as er:
        print("Caught a garden error:", er)
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_error_types()
