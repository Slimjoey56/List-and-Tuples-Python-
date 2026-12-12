"""What enumerate() really returns: tuples, which can be unpacked."""

# Each item from enumerate() is a tuple (index, value)...
for pair in enumerate("abcdefgh"):
    index, character = pair  # ...which we unpack into two names
    print(index, character)

# Unpacking works on any tuple, not just inside a loop.
index, character = (0, "a")
print(index)
print(character)
