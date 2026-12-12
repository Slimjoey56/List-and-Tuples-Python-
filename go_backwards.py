"""Deleting items while looping: iterate BACKWARDS by index.

Deleting while moving forwards shifts the remaining items left, so the loop
would skip the item straight after each deletion. Going backwards only ever
shifts items we have already checked.
"""

data = [104, 101, 4, 105, 308, 103, 5,
        107, 100, 306, 106, 102, 108]

MIN_VALID = 100
MAX_VALID = 200

for index in range(len(data) - 1, -1, -1):
    if data[index] < MIN_VALID or data[index] > MAX_VALID:
        print(f"Removing {data[index]} at index {index}")
        del data[index]

print(data)
