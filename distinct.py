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

AI Tool Citation
Google. (2025). Gemini [Large language model]. https://gemini.google.com
Use: Converted my handwritten pseudocode for this problem into Python code.
Conversation: https://share.gemini.google/eCMlmy69B1uh
Code repository: https://github.com/hubuser1206/CISC121-A2
