import math


def dist(created_positions: tuple, starting_position: tuple) -> float:
    dist_x = math.sqrt((created_positions[0] - starting_position[0])**2 +
                       (created_positions[1] - starting_position[1])**2 +
                       (created_positions[2] - starting_position[2])**2)
    return dist_x


def parsing(string: str) -> tuple | None:
    try:
        parts = string.split(",")
        if len(parts) != 3:
            raise ValueError(parts)
        x = int(parts[0])
        y = int(parts[1])
        z = int(parts[2])
        tup_1 = (x, y, z)
    except ValueError as er:
        print(f"Error parsing coordinates: invalid literal {er}")
        print(f'Error details - Type: ValueError, Args: ("{er}",)')
        return None
    return tup_1


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    created_positions = (10, 20, 5)
    starting_position = (0, 0, 0)

    print(f"Position created: {created_positions}")
    dist_1 = dist(created_positions, starting_position)
    print(f"Distance between {starting_position} and "
          f"{created_positions}: {dist_1:.2f}\n")

    print('Parsing coordinates: "3,4,0"')
    string = "3,4,0"
    tup_1 = parsing(string)
    if tup_1 is not None:
        dist_2 = dist(tup_1, starting_position)
        print(f"Parsed position: {tup_1}")
        print(f"Distance between {starting_position} and {tup_1}: {dist_2}\n")

    print('Parsing invalid coordinates: "abc,def,ghi"')
    string_2 = "abc,def,ghi"
    tup_2 = parsing(string_2)

    print("\nUnpacking demonstration:")
    x, y, z = tup_1
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")
