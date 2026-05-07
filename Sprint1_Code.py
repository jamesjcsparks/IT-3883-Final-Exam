# Sprint 1 - Coin Converter

def convert(sentence):
    coins = {
        "penny": 0.01,
        "nickel": 0.05,
        "dime": 0.10,
        "quarter": 0.25
    }

    total = 0
    parts = sentence.split("and")

    for part in parts:
        words = part.strip().split()

        # skip bad parts (keeps it from crashing)
        if len(words) < 2:
            continue

        num = int(words[0])
        coin = words[1].lower()

        # fix plural (nickels -> nickel)
        if coin.endswith("s"):
            coin = coin[:-1]

        if coin in coins:
            total += num * coins[coin]

    return round(total, 2)


# run program
user_input = input("Enter coins: ")
print(convert(user_input))