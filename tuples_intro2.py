"""Tuples can't be changed, but they can be converted to a list that can."""

# The parentheses are optional: the commas are what make a tuple.
welcome = "Welcome to my Nightmare", "Alice Cooper", 1975
bad = "Bad Company", "Bad Company", 1974
budgie = "Nightflight", "Budgie", 1981
imelda = "More Mayhem", "Imelda May", 2011
metallica = "Ride the Lightning", "Metallica", 1984

print(metallica)
print(metallica[0])
print(metallica[1])
print(metallica[2])

# metallica[0] = "Master of Puppets" would raise TypeError: tuples are immutable.
metallica2 = list(metallica)
metallica2[0] = "Master of Puppets"
print(metallica2)
