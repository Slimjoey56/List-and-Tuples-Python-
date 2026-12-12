"""Creating, combining, sorting and copying lists."""

empty_list = []
even = [2, 4, 6, 8]
odd = [1, 3, 5, 7, 9]

numbers = even + odd  # + creates a new list
print(numbers)

# sorted() returns a NEW sorted list and leaves the original unchanged.
sorted_numbers = sorted(numbers)
print(sorted_numbers)
print(numbers)

# sorted() and list() accept any iterable, including a string.
digits = sorted("432985617")
print(digits)

digits = list("432985617")
print(digits)

# Three equivalent ways to copy a list: list(numbers), numbers[:], numbers.copy()
more_numbers = numbers.copy()
print(more_numbers)

print(numbers is more_numbers)  # False: two different list objects
print(numbers == more_numbers)  # True: with equal contents
