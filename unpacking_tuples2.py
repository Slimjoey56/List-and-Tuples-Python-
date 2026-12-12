"""Unpacking tuples into meaningful names instead of using indexes."""

welcome = "Welcome to my Nightmare", "Alice Cooper", 1975
bad = "Bad Company", "Bad Company", 1974
budgie = "Nightflight", "Budgie", 1981
imelda = "More Mayhem", "Imelda May", 2011
metallica = "Ride the Lightning", "Metallica", 1984

title, artist, year = metallica
print(title)
print(artist)
print(year)

table = ("coffee table", 200, 100, 75, 34.50)

# Index-based access works but hides the meaning...
print(table[1] * table[2])

# ...whereas unpacking makes the calculation self-explanatory.
name, length, width, height, price = table
print(length * width)
