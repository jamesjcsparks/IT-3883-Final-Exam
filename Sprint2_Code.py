# Sprint 2 - Improved Coin Converter

def convert(sentence):
    coins = {
        "penny": 0.01,
        "nickel": 0.05,
        "dime": 0.10,
        "quarter": 0.25
    }

    if sentence.strip() == "":
        return "Error: empty input"

    total = 0
    parts = sentence.lower().split("and")

    for part in parts:
        words = part.strip().split()

        if len(words) < 2:
            return "Error: bad format"

        # check number
        try:
            num = int(words[0])
        except:
            return "Error: invalid number"

        coin = words[1]

        # fix plural
        if coin.endswith("s"):
            coin = coin[:-1]

        # check coin validity
        if coin not in coins:
            return "Error: invalid coin"

        total += num * coins[coin]

    return format(total, ".2f")


# run program
user_input = input("Enter coins: ")
print(convert(user_input))