class PlantError(Exception):
    pass


def water_plants(plant_list: list) -> None:
    try:
        print("Opening watering system")
        for plant in plant_list:
            if plant == "broken_plant":
                raise PlantError("Cannot water None - invalid plant!")
            print("Watering", plant)
    except PlantError as e:
        print("Error:", e)
        raise e
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")

    print("Testing normal watering...")
    try:
        water_plants(["tomato", "lettuce", "carrots"])
    except PlantError:
        pass
    else:
        print("Watering completed successfully!")

    print("\nTesting with error...")
    try:
        water_plants(["tomato", "broken_plant"])
    except PlantError:
        pass
    else:
        print("Watering completed successfully!")

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
