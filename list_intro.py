"""Creating lists, looping over them, indexing and slicing."""

computer_parts = [
    "computer",
    "monitor",
    "keyboard",
    "mouse",
    "mouse mat",
]

for part in computer_parts:
    print(part)

print()
print(computer_parts[2])        # keyboard
print(computer_parts[4:0:-1])   # backwards from index 4 down to index 1
print(computer_parts[-1])       # last item: mouse mat
print(computer_parts[-1:-5:-1]) # the last four items, reversed
