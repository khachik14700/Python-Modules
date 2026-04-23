class Plant:
    def __init__(self, name: str, starting_height:
                 int, starting_age: int) -> None:
        self.name = name
        self.starting_height = starting_height
        self.starting_age = starting_age

    def __str__(self) -> str:
        return (f"{self.name} ({self.starting_height}cm,"
                f"{self.starting_age} days)")


if __name__ == "__main__":
    plant_list = []
    plant_list.append(Plant("Rose", 25, 30))
    plant_list.append(Plant("Oak", 200, 365))
    plant_list.append(Plant("Cactus", 5, 90))
    plant_list.append(Plant("Sunflower", 80, 45))
    plant_list.append(Plant("Fern", 15, 120))

    print("=== Plant Factory Output ===")
    for i in range(5):
        print("Created:", plant_list[i])
    print(f"Total plants created: {i + 1}")
