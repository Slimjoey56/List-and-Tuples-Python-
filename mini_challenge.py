"""Challenge: turn a list of single characters into a list of integers."""

generated_list = ["9", " ",
                  "2", "2", "3", " ",
                  "3", "7", "2", " ",
                  "0", "3", "6", " ",
                  "8", "5", "4", " ",
                  "7", "7", "5", " ",
                  "8", "0", "7"]

# Join the characters into one string, then split on the spaces.
values = "".join(generated_list)
print(values)

values_list = values.split()
print(values_list)

# Approach 1: convert each element in place.
for index in range(len(values_list)):
    values_list[index] = int(values_list[index])
print(values_list)

# Approach 2: build a new list (usually clearer, and leaves the input untouched).
integer_values = []
for value in values.split():
    integer_values.append(int(value))
print(integer_values)

# Idiomatic one-liner using a list comprehension.
print([int(value) for value in values.split()])
