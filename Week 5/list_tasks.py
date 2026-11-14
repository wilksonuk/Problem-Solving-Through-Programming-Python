def directions():
    steps = []
    steps.append("Move Forward")
    steps.append("Move Backward")
    steps.append("Turn Left")
    steps.append("Turn Right")
    return steps


def run_task1():
    steps = directions()
    print(steps)


run_task1()
