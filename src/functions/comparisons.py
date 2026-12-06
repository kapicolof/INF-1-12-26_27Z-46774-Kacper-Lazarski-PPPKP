def is_equal(a, b):
    # Check if a is equal to b.
    return a == b
    pass


def is_greater(a, b):
    # Check if a is greater than b.
    return a > b
    pass


def is_less(a, b):
    # Check if a is less than b.
    return a < b
    pass


def is_between(value, lower, upper):
    # Check if value is between lower and upper, including both ends.
    return lower <= value <= upper
    pass


def compare(a, b):
    # Return whether a is less than, equal to, or greater than b.
    if a < b:
        return "less"
    elif a > b:
        return "greater"
    else:
        return "equal"
    pass


def are_all_equal(values):
    # Check if all values are the same.
    return len(set(values)) <= 1
    pass


def max_of_three(a, b, c):
    # Return the largest of the three values.
    return max(a, b, c)
    pass
