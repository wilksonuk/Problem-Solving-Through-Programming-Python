def observed():
    observations = []
    for i in range (7):
        value = input(f"Enter observation {i + 1} of 7: ")
        observations.append(value)
    return observations

def run_task2():
    print("Counting observations...")
    data = observed()
    counts = set()
    for value in data:
        counts.add((value, data.count(value)))
    print(counts)

if __name__ == "__main__":
    run_task2()