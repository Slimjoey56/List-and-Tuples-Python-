"""A list of tuples, and two ways to unpack each tuple inside a loop."""

albums = [
    ("Welcome to my Nightmare", "Alice Cooper", 1975),
    ("Bad Company", "Bad Company", 1974),
    ("Nightflight", "Budgie", 1981),
    ("More Mayhem", "Imelda May", 2011),
    ("Ride the Lightning", "Metallica", 1984),
]

print(len(albums))

# Option 1: unpack directly in the for statement.
for name, artist, year in albums:
    print(f"Album: {name}, Artist: {artist}, Year: {year}")

# Option 2: take the whole tuple, then unpack it in the loop body.
for album in albums:
    name, artist, year = album
    print(f"Album: {name}, Artist: {artist}, Year: {year}")
