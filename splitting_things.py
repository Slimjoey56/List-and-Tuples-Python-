"""str.split(): break a string into a list of parts."""

pangram = """The quick brown
fox jumps\tover
 the lazy dog"""

# With no argument, split() treats any run of whitespace (spaces, tabs,
# newlines) as one separator.
words = pangram.split()
print(words)

# With an argument, split() breaks on exactly that string.
numbers = "9,223,372,036,854,775,807"
print(numbers.split(","))
