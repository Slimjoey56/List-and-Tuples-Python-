"""The same backwards deletion using reversed() and enumerate().

enumerate(reversed(data)) counts 0, 1, 2... from the end, so the real index is
top_index - index.
"""

data = [104, 101, 4, 105, 308, 103, 5,
        107, 100, 306, 106, 102, 108]

MIN_VALID = 100
MAX_VALID = 200
top_index = len(data) - 1

for index, value in enumerate(reversed(data)):
    if value < MIN_VALID or value > MAX_VALID:
        print(f"Removing {value} at index {top_index - index}")
        del data[top_index - index]

print(data)

# For everyday code, building a new list is simpler and avoids index arithmetic:
#     data = [value for value in data if MIN_VALID <= value <= MAX_VALID]
