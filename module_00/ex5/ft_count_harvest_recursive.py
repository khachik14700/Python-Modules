def helper(i, days):
    if i <= days:
        print(f"Day {i}")
        i += 1
        helper(i, days)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    helper(1, days)
    print("Harvest time!")
