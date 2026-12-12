"""Reading values out of nested lists and tuples, one level at a time."""

from nested_data1 import SONG_TITLE, SONGS, albums

# Unpack each album tuple directly in the for statement.
for name, artist, year, songs in albums:
    print(f"Album: {name} Artist: {artist} Year: {year} Songs: {songs}")

print()

album = albums[2]       # the third album (a tuple)
print(album)

songs = album[SONGS]    # its list of songs
print(songs)

song = songs[1]         # the second song: (track_number, title)
print(song)
print(song[SONG_TITLE])  # just the title
