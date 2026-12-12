"""str.join(): combine a list of strings with a separator between each one."""

flowers = [
    "Daffodil",
    "Evening Primrose",
    "Hydrangea",
    "Iris",
    "Lavender",
    "Sunflower",
    "Tiger lily",
]

separator = ", "
output = separator.join(flowers)
print(output)

print(",".join(flowers))  # join() is called on the separator, not on the list
