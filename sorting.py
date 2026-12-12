"""sorted() versus list.sort(), and case-insensitive sorting with key=."""

# This sentence deliberately misses some letters ("qick", "jump"); sorting its
# characters makes it easy to spot which letters of the alphabet are absent.
pangram = "The qick brown fox jump over the lazy dog"

letters = sorted(pangram)
print(letters)  # uppercase sorts before lowercase by default

numbers = [2.3, 4.5, 8.7, 3.1, 9.2, 1.6]
sorted_numbers = sorted(numbers)  # new list; the original is unchanged
print(sorted_numbers)
print(numbers)

numbers.sort()  # sorts the original list in place
print(numbers)

# key=str.casefold compares letters case-insensitively, so "T" sorts with "t".
missing_letter = sorted(pangram, key=str.casefold)
print(missing_letter)
