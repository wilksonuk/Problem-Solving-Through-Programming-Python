def likelihood_min_max():
    """Return the smallest and largest likelihoods (%) as a tuple."""
    # Likelihood (%) that each step will fall
    likelihoods = (50, 38, 27, 99, 4)

    # Find the lowest and highest values in the tuple
    min_value = min(likelihoods)
    max_value = max(likelihoods)

    # Return both values together as a tuple: (minimum, maximum)
    return (min_value, max_value)


def run_task2():
    """Display the minimum and maximum likelihoods of a step falling."""
    # Store the returned (minimum, maximum) tuple in a local variable
    min_max = likelihood_min_max()

    # Index 0 holds the minimum, index 1 holds the maximum
    print(f"Minimum likelihood of falling: {min_max[0]}%")
    print(f"Maximum likelihood of falling: {min_max[1]}%")


run_task2()
