"""Mutable objects: lists are changed in place, and every name sees the change.

Compare with immutable.py. Here, two names refer to ONE list, so changing it
through either name affects both.
"""

shopping_list = ["milk", "pasta", "eggs", "spam", "bread", "rice"]
another_list = shopping_list
print(id(shopping_list))
print(id(another_list))  # same object

# For lists, += extends the existing list in place, so the id stays the same.
shopping_list += ["cookies"]
print(shopping_list)
print(id(shopping_list))

# Chained assignment: every name refers to the same list object.
a = b = c = d = e = f = another_list
print(a)

print("adding cream")
b.append("cream")
print(c)  # the change made through b is visible through c and d too
print(d)
