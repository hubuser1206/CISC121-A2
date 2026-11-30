def distinct(A: list[int]) -> int:
    # Create an empty set S to store unique values
    S = set()

    # For each value x in A, add x to the set S
    for x in A:
        S.add(x)

    # Return the magnitude (number of elements) of S
    return len(S)


# Example usage
print(distinct([2, 1, 1, 2, 3, 1]))  # Output: 3
