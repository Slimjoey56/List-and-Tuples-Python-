"""In-place methods: extend() and sort() change the list itself.

another_even refers to the same list, so it shows every change too.
"""

even = [2, 4, 6, 8]
odd = [1, 3, 5, 7, 9]

even.extend(odd)  # appends every item of odd onto even
print(even)

another_even = even
print(another_even)

even.sort(reverse=True)  # sorts in place and returns None
print(even)
print(another_even)      # same object, so it is sorted too
