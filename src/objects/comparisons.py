class Comparator:
    def is_equal(self, a, b):
        # Check if a is equal to b.
        return a == b
        pass

    def is_greater(self, a, b):
        # Check if a is greater than b.
        return a > b
        pass

    def is_less(self, a, b):
        # Check if a is less than b.
        return a < b
        pass

    def is_between(self, value, lower, upper):
        # Check if value is between lower and upper, including both ends.
        return lower <= value <= upper
        pass

    def compare(self, a, b):
        # Return whether a is less than, equal to, or greater than b.
        if a < b:
            return "less"
        elif a > b:
            return "greater"
        else:
            return "equal"
        pass

    def are_all_equal(self, values):
        # Check if all values are the same.
        return len(set(values)) <= 1
        pass

    def max_of_three(self, a, b, c):
        # Return the largest of the three values.
        return max(a, b, c)
        pass
