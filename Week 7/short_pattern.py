# A program to help identify patterns.
# Each pattern is stored as a dictionary holding its sequence and how many
# times it occurs. The patterns are then collected into one dictionary and
# displayed as key-value pairs.


def short_pattern():
    # Create an empty dictionary to hold the short pattern
    pattern = {}
    # Store the sequence and the number of times it occurs
    pattern["sequence"] = "101"
    pattern["occurrences"] = 5
    # Return the dictionary to the caller
    return pattern


def medium_pattern():
    # Create an empty dictionary to hold the medium pattern
    pattern = {}
    # Store the sequence and the number of times it occurs
    pattern["sequence"] = "111000"
    pattern["occurrences"] = 25
    # Return the dictionary to the caller
    return pattern


def long_pattern():
    # Create an empty dictionary to hold the long pattern
    pattern = {}
    # Store the sequence and the number of times it occurs
    pattern["sequence"] = "1100110011001100"
    pattern["occurrences"] = 50
    # Return the dictionary to the caller
    return pattern


def run_task3():
    print("Analysing patterns...")

    # Build a dictionary whose values are the dictionaries returned by the
    # three pattern functions (a dictionary inside a dictionary)
    patterns = {
        "short sequence": short_pattern(),
        "medium sequence": medium_pattern(),
        "long sequence": long_pattern(),
    }

    # Loop through each key-value pair and display it on its own line
    for name, pattern in patterns.items():
        print(f"{name}: {pattern}")


# Only run the program when this file is run directly
if __name__ == "__main__":
    run_task3()