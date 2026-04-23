class Plant:
    def __init__(self, name: str, height: int) -> None:
        self._name = name
        self._height = height

    def __str__(self) -> str:
        return (f"{self._name}: {self._height}cm")


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self._color = color
        self._is_blooming = False

    def bloom(self) -> str:
        self._is_blooming = True

    def __str__(self) -> str:
        base = super().__str__()
        if self._is_blooming:
            return (f"{base}, {self._color} flowers (blooming)")
        else:
            return (f"{base}, {self._color} flowers (not blooming)")


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, color:
                 str, prize_points: int) -> None:
        super().__init__(name, height, color)
        self._prize_points = prize_points

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base}, Prize points: {self._prize_points}"


class GardenManager:
    _total_gardens = 0

    def __init__(self, garden_name: str) -> None:
        self._name = garden_name
        self._ls = []
        self._total_growth = 0
        GardenManager._total_gardens += 1

    def add_plant(self, plant: Plant) -> None:
        print(f"Added {plant._name} to {self._name}'s garden")
        self._ls.append(plant)

    def grow_all(self) -> None:
        print(f"{self._name} is helping all plants grow...")
        for plant in self._ls:
            plant._height += 1
            self._total_growth += 1
            print(f"{plant._name} grew 1cm")

    def report(self) -> None:
        print(f"=== {self._name}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self._ls:
            print(f"- {plant.__str__()}")

        print()
        stats = GardenManager.GardenStats(self._ls)
        print(f"Plants added: {stats.total_plants()}, "
              f"Total growth: {self._total_growth}cm")
        stats.types()

    class GardenStats:
        def __init__(self, plants: list) -> None:
            self._plants = plants

        def total_plants(self) -> int:
            return len(self._plants)

        def total_height(self) -> int:
            total = 0
            for plant in self._plants:
                total += plant._height
            return total

        def types(self) -> None:
            regular = 0
            flowering = 0
            prize = 0
            for plant in self._plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flowering += 1
                elif isinstance(plant, Plant):
                    regular += 1
            print(f"Plant types: {regular} regular, {flowering} "
                  f"flowering, {prize} prize flowers")

    @classmethod
    def create_garden_network(cls, names: list) -> list:
        return [cls(name) for name in names]

    @staticmethod
    def validate_height(height: int) -> bool:
        return (height > 0)

    @classmethod
    def get_total_gardens(cls) -> int:
        return cls._total_gardens

    def get_garden_height(self) -> int:
        stats = GardenManager.GardenStats(self._ls)
        return stats.total_height()

    def get_name(self) -> str:
        return self._name


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    print()

    gardens = GardenManager.create_garden_network(["Alice", "Bob"])
    manager = gardens[0]
    manager.add_plant(Plant("Oak Tree", 100))
    rose = FloweringPlant("Rose", 25, "red")
    rose.bloom()
    manager.add_plant(rose)
    prize_flower = PrizeFlower("Sunflower", 50, "yellow", 10)
    prize_flower.bloom()
    manager.add_plant(prize_flower)
    print()

    manager.grow_all()
    print()

    manager.report()
    print()

    print(f"Height validation test: {GardenManager.validate_height(25)}")
    scores = [f"{gardens[i].get_name()}: {gardens[i].get_garden_height()}"
              for i in range(GardenManager.get_total_gardens())]
    print(f"Garden scores - {', '.join(scores)}")
    print(f"Total gardens managed: {GardenManager.get_total_gardens()}")
