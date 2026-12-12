"""print() keyword arguments: sep sets what goes between the values."""

name = "Tim"
age = 10

print(name, age, "python", 2020)            # default separator is one space
print(name, age, "python", 2020, sep=", ")  # custom separator
