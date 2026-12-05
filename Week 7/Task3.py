def observed_items():
    observations = []
    for i in range(5):
        print("Please enter an observation:")
        observations.append(input())
    return observations


def remove_observations(observations):
    print()
    print("Do you wish to remove an observation (yes/no)?")
    answer = input()
    while answer == "yes":
        print()
        print("What observation do you wish to remove?")
        observation = input()
        if observation in observations:
            observations.remove(observation)
            print("Done!")
        else:
            print(f"{observation} was not observed.")
        print()
        print("Do you wish to remove an observation (yes/no)?")
        answer = input()


def run_task3():
    print("Counting observations...")
    data = observed_items()
    remove_observations(data)

    counts = set()
    for value in data:
        counts.add((value, data.count(value)))

    print()
    print("Observations:")
    for value, count in sorted(counts):
        print(f"{value} observed {count} times")


if __name__ == "__main__":
    run_task3()