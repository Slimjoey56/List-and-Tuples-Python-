"""Immutable objects: "changing" a string actually creates a new object.

id() returns an object's identity. After += the name `result` points at a brand
new string, while `another_result` still refers to the original.
"""

result = "Correct"
another_result = result
print(id(result))
print(id(another_result))  # same id: both names refer to one object

result += "ish"
print(id(result))          # new id: a new string was created
print(id(another_result))  # unchanged: the original string still exists
