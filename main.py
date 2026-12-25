import change

MAX_AMOUNT = 100000


def read_amount():
    amount = int(input("Amount: "))
    if amount > MAX_AMOUNT:
        raise ValueError(f"amount must be {MAX_AMOUNT} or less")
    return amount


def give_change():
    result = change.greedy(read_amount())
    print(f"Give {change.describe(result)} ({change.pieces(result)} notes and coins)")


def compare():
    coins = [int(word) for word in input("Coin values: ").split()]
    amount = read_amount()
    for name, method in (("Greedy", change.greedy), ("Fewest", change.fewest)):
        result = method(amount, coins)
        total = "-" if result is None else change.pieces(result)
        print(f"{name}: {change.describe(result)}  (pieces: {total})")


def pack():
    items, size = int(input("Items: ")), int(input("Items per box: "))
    boxes = change.boxes_needed(items, size)
    print(f"Full boxes  : {items // size}")
    print(f"Boxes needed: {boxes}")


MENU = {"1": ("Give change in rupees", give_change),
        "2": ("Greedy against fewest coins", compare),
        "3": ("Pack items into boxes", pack)}


def main():
    while True:
        print()
        for key, (name, _) in MENU.items():
            print(f"{key}) {name}")
        choice = input("Pick one (q to quit): ").strip()
        if choice == "q":
            break
        if choice not in MENU:
            print("Unknown choice.")
            continue
        try:
            MENU[choice][1]()
        except ValueError as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
