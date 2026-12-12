"""Replacing part of a list by assigning to a slice."""

computer_parts = [
    "computer",
    "monitor",
    "keyboard",
    "mouse",
    "mouse mat",
]
print(computer_parts)

print(computer_parts[3:])  # ['mouse', 'mouse mat']

# Slice assignment replaces the two items with one: the list can change length.
computer_parts[3:] = ["trackball"]
print(computer_parts)
