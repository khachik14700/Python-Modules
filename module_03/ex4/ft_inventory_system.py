import sys


def sort_dict(dic: dict) -> dict:
    sorted_dict = {}
    while dic:
        for max_key, max_val in dic.items():
            break
        for key, value in dic.items():
            if value > max_val:
                max_val = value
                max_key = key
        sorted_dict[max_key] = max_val
        dic.pop(max_key)
    return sorted_dict


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    argc = len(sys.argv)
    flag = 0
    inventory = {}
    if argc == 1:
        print("No values")
        flag = 1
    else:
        for i in range(1, argc):
            try:
                arg = sys.argv[i]
                ls = arg.split(":")
                if len(ls) != 2:
                    raise ValueError("arg type key:val")
                else:
                    kay = ls[0]
                    val = int(ls[1])
                    if val < 0:
                        raise ValueError("quality cant be negative")
                    inventory[kay] = inventory.get(kay, 0) + val
            except ValueError as er:
                print(f"Error {er}")
                flag = 1

    if flag == 0:
        total = 0
        for val in inventory.values():
            total += val

        print(f"Total items in inventory: {total}")
        print(f"Unique item types: {len(inventory)}")

        print("\n=== Current Inventory ===")
        max_val = -1
        min_val = total + 1
        inventory_s = {}
        for key, val in inventory.items():
            inventory_s[key] = val
        inventory_s = sort_dict(inventory_s)
        for key, val in inventory_s.items():
            print(f"{key}: {val} units ({(val/total * 100):.1f})%")
            if (val > max_val):
                max_key = key
                max_val = val
            if (val < min_val):
                min_key = key
                min_val = val

        print("\n=== Inventory Statistics ===")
        print(f"Most abundant: {max_key} ({max_val} units)")
        print(f"Least abundant: {min_key} ({min_val} unit)")

        print("\n=== Item Categories ===")
        moderate = {}
        scarce = {}
        restock = {}
        for key, val in inventory.items():
            if (val >= 5):
                moderate[key] = val
            else:
                if (val <= 1):
                    restock[key] = val
                scarce[key] = val
        print(f"Moderate: {moderate}")
        print(f"Scarce: {scarce}")

        print("\n=== Management Suggestions ===")
        print(f"Restock needed: {', '.join(restock)}")

        print("\n=== Dictionary Properties Demo ===")
        print(f"Dictionary keys: {', '.join(inventory)}")
        print(f"Dictionary values: "
              f"{', '.join([str(value) for value in inventory.values()])}")
        if "sword" in inventory:
            print("Sample lookup - 'sword' in inventory: True")
        else:
            print("Sample lookup - 'sword' in inventory: False")
