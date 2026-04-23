class SecurePlant:
    def __init__(self, name: str, starting_height:
                 int = 0, starting_age: int = 0) -> None:
        print(f"Plant created: {name}")
        self.name = name
        self._starting_height = starting_height
        self._starting_age = starting_age

        if (starting_height < 0):
            self._starting_height = 0
            print(f"Invalid operation attempted: "
                  f"height {starting_height}cm [REJECTED]")
            print("Security: Negative height rejected")
        if (starting_age < 0):
            print(f"Invalid operation attempted: age "
                  f"{starting_age}days [REJECTED]")
            print("Security: Negative age rejected")
            self._starting_age = 0

    def get_height(self) -> int:
        return self._starting_height

    def get_age(self) -> int:
        return self._starting_age

    def set_height(self, starting_height: int) -> None:
        if starting_height >= 0:
            print(f"Height updated: {starting_height}cm [OK]")
            self._starting_height = starting_height
        else:
            print(f"Invalid operation attempted: height "
                  f"{starting_height}cm [REJECTED]")
            print("Security: Negative height rejected")

    def set_age(self, starting_age: int) -> None:
        if starting_age >= 0:
            print(f"Age updated: {starting_age} days [OK]")
            self._starting_age = starting_age
        else:
            print(f"Invalid operation attempted: age "
                  f"{starting_age}days [REJECTED]")
            print("Security: Negative age rejected")


if __name__ == "__main__":
    plant_1 = SecurePlant("Rose", 25, 30)
    plant_1.set_height(25)
    plant_1.set_age(30)
    print()
    plant_1.set_height(-5)
    print()
    print(f"Current plant: {plant_1.name} ({plant_1.get_height()}cm, "
          f"{plant_1.get_age()} days)")
