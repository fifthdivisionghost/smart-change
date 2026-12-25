"""Greedy choices, and floor and ceiling division."""

RUPEES = [500, 200, 100, 50, 20, 10, 5, 2, 1]


def check(amount, coins):
    if amount < 0:
        raise ValueError("amount must not be negative")
    if not coins or min(coins) < 1:
        raise ValueError("coins must be whole numbers above zero")


def greedy(amount, coins=RUPEES):
    """Always take the biggest coin that fits. None if it gets stuck."""
    check(amount, coins)
    result = {}
    for coin in sorted(coins, reverse=True):
        count = amount // coin
        if count:
            result[coin] = count
            amount %= coin
    return result if amount == 0 else None


def fewest(amount, coins=RUPEES):
    """Solve every smaller amount first, so the answer is always the best one."""
    check(amount, coins)
    best = [0] + [None] * amount
    last = [0] * (amount + 1)
    for target in range(1, amount + 1):
        for coin in coins:
            if coin <= target and best[target - coin] is not None:
                count = best[target - coin] + 1
                if best[target] is None or count < best[target]:
                    best[target], last[target] = count, coin
    if best[amount] is None:
        return None
    result = {}
    while amount > 0:
        result[last[amount]] = result.get(last[amount], 0) + 1
        amount -= last[amount]
    return result


def pieces(result):
    return sum(result.values())


def describe(result):
    if result is None:
        return "not possible"
    if not result:
        return "nothing to give"
    return " + ".join(f"{count} x {coin}" for coin, count in
                      sorted(result.items(), reverse=True))


def boxes_needed(items, box_size):
    """Ceiling division: a part-filled box still counts as a box."""
    if items < 0 or box_size < 1:
        raise ValueError("items must not be negative and a box must hold something")
    return -(-items // box_size)
