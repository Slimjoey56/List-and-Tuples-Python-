"""Sorting names case-insensitively, so "eric" isn't placed after "Terry"."""

names = [
    "Graham",
    "John",
    "terry",
    "eric",
    "Terry",
    "michael",
]

names.sort(key=str.casefold)
print(names)
