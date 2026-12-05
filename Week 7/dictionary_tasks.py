def pattern():
    sequences = {}
    sequences["Short Sequence"] = 3
    sequences["Medium Sequence"] = 2
    sequences["Long Sequence"] = 1
    return sequences


def run():
    print(pattern())


if __name__ == "__main__":
    run()