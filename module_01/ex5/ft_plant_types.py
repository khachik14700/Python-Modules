class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def __str__(self) -> str:
        return (f"{self._name}: {self._height}cm,"
                f" {self._age} days")


class Flower(Plant):
    def __init__(self, name: str, height: int,
                 age: int, flower_color: str) -> None:
        super().__init__(name, height, age)
        self._flower_color = flower_color

    def bloom(self) -> str:
        return f"{self._name} is blooming beautifully!"

    def __str__(self) -> str:
        base = super().__str__()
        return (f"{base}, {self._flower_color} color")


class Tree(Plant):
    def __init__(self, name: str, height: int,
                 age: int, trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> str:
        return f"{self._name} provides 78 square meters of shade"

    def __str__(self) -> str:
        base = super().__str__()
        return (f"{base}, {self._trunk_diameter} diameter")


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def nutritional_value(self) -> str:
        return f"{self._name} is rich in vitamin {self._nutritional_value}"

    def __str__(self) -> str:
        base = super().__str__()
        return (f"{base}, {self._harvest_season} harvest")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print()
    flower = Flower("Rose", 25, 30, "red")
    flower_2 = Flower("Tulip", 30, 50, "blue")
    print(flower)
    print(flower.bloom())
    print()
    print(flower_2)
    print(flower_2.bloom())
    print()
    tree = Tree("Oak", 500, 1825, 50)
    tree_2 = Tree("Juniper", 1500, 125, 70)
    print(tree)
    print(tree.produce_shade())
    print()
    print(tree_2)
    print(tree_2.produce_shade())
    print()
    veget = Vegetable("Tomato", 80, 90, "summer", "C")
    veget_2 = Vegetable("Carrots", 50, 60, "summer", "A")
    print(veget)
    print(veget.nutritional_value())
    print()
    print(veget_2)
    print(veget_2.nutritional_value())
