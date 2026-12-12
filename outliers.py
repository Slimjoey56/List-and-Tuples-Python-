"""Removing a known range of items with slice deletion: del list[start:stop].

This only works because we already know where the outliers are.
data_cleaning_project.py finds the positions automatically.
"""

data = [4, 5, 104, 105, 110, 120, 130, 130, 150,
        160, 170, 183, 185, 187, 188, 191, 350, 360]

del data[0:2]   # remove the two low values at the front
print(data)

del data[14:]   # remove everything after the 14 valid values
print(data)
