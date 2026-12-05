def observed():
    observations = []
    for i in range(7):
        print("Please enter an observation:")
        observations.append(input())
    return observations


def run_task2():
    print("Counting observations...")
    data = observed()
    counts = set()
    for value in data:
        counts.add((value, data.count(value)))
    print()
    for value, count in counts:
        print(f"{value} observed {count} times.")


if __name__ == "__main__":
    run_task2()