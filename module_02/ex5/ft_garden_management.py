class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self) -> None:
        self._plants = {}
        self.tank = 0

    def add_plant(self, plant_name: str, water_level: int,
                  sunlight_hours: int) -> None:
        try:
            if plant_name == "":
                raise PlantError("Plant name cannot be empty!")
            self._plants[plant_name] = {"water_level": water_level,
                                        "sunlight_hours": sunlight_hours}
            print(f"Added {plant_name} successfully")
            self.tank += 1
        except GardenError as e:
            print("Error adding plant:", e)

    def water_plants(self) -> None:
        try:
            flag = 0
            for plant in self._plants:
                if self.tank <= 0:
                    flag = 0
                    raise WaterError("Not enough water in tank")
                if flag == 0:
                    print("Opening watering system")
                    flag = 1
                self._plants[plant]["water_level"] += 1
                self.tank -= 1
                print("Watering", plant, "- success")
        except GardenError as er:
            print("Caught GardenError:", er)
            self.tank = 10
            print("System recovered and continuing...")
        finally:
            if flag:
                print("Closing watering system (cleanup)")

    def check_plant_health(self) -> None:
        for plant in self._plants:
            try:
                if self._plants[plant]["water_level"] > 10:
                    raise WaterError(f"Water level "
                                     f"{self._plants[plant]['water_level']}"
                                     f" is too high (max 10)")
                elif self._plants[plant]["water_level"] < 1:
                    raise WaterError(f"Water level "
                                     f"{self._plants[plant]['water_level']}"
                                     f" is too low (min 1)")

                if self._plants[plant]["sunlight_hours"] < 2:
                    raise PlantError(f"Sunlight hours "
                                     f"{self._plants[plant]['sunlight_hours']}"
                                     f" is too low (min 2)")
                elif self._plants[plant]["sunlight_hours"] > 12:
                    raise PlantError(f"Sunlight hours "
                                     f"{self._plants[plant]['sunlight_hours']}"
                                     f" is too high (max 12)")

                print(f"{plant}: healthy (water: "
                      f"{self._plants[plant]['water_level']},"
                      f" sun: {self._plants[plant]['sunlight_hours']})")
            except GardenError as er:
                print(f"Error checking {plant}:", er)


def test_garden_management() -> None:
    print("=== Garden Management System ===\n")

    garden = GardenManager()
    print("Adding plants to garden...")
    garden.add_plant("tomato", 4, 8)
    garden.add_plant("lettuce", 14, 6)
    garden.add_plant("", 5, 5)
    print()
    print("Watering plants...")
    garden.water_plants()
    print()
    print("Checking plant health...")
    garden.check_plant_health()
    print()
    print("Testing error recovery...")
    garden.water_plants()
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
