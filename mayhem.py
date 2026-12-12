"""Indexing deep into nested data: getting the song "Mayhem" in one expression."""

from nested_data1 import SONG_TITLE, SONGS, albums

for name, artist, year, songs in albums:
    print(f"Album: {name} Artist: {artist} Year: {year} Songs: {songs}")

# Step by step...
album = albums[3]
print(album)

songs = album[SONGS]
print(songs)

song = songs[2]
print(song)
print(song[SONG_TITLE])

# ...and the same lookup chained into one expression.
mayhem = albums[3][SONGS][2][SONG_TITLE]
print(mayhem)

print(albums[3])
print(albums[3][3][2][1])  # with raw indexes the meaning is much harder to see
