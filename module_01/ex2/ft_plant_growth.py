class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.plant_age = age

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.plant_age += 1

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm, {self.plant_age} days old"


if __name__ == "__main__":
    plant_1 = Plant("Rose", 25, 30)

    print("=== Day 1 ===")
    print(plant_1.get_info())
    start = plant_1.height
    for _ in range(6):
        plant_1.grow()
        plant_1.age()

    print("=== Day 7 ===")
    print(plant_1.get_info())
    end = plant_1.height - start
    print(f"Growth this week: +{end}cm")
