"""Chained assignment and unpacking sequences into several variables."""

# Chained assignment gives every name the same value.
a = b = c = e = f = 42
print(c)

# Unpacking: the number of names must match the number of values.
x, y, z = 1, 2, 76
print(x)
print(y)
print(z)

print("unpacking a tuple")
data = 1, 2, 76  # the commas make this a tuple
x, y, z = data
print(x)
print(y)
print(z)

print("unpacking a list")
data_list = [12, 13, 14]
p, q, r = data_list
print(p)
print(q)
print(r)
