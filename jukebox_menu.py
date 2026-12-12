"""Jukebox: choose an album, then a song, using the nested album data.

Any invalid album choice (including non-numeric input) exits the program.
"""

from nested_data1 import SONG_TITLE, SONGS, albums


def read_choice() -> int | None:
    """Read a menu number; return None for anything that isn't a whole number."""
    text = input().strip()
    return int(text) if text.isdigit() else None


while True:
    print("Please choose your album (invalid choice exits):")
    for index, (title, artist, year, songs) in enumerate(albums, start=1):
        print(f"{index}: {title}")

    choice = read_choice()
    if choice is None or not 1 <= choice <= len(albums):
        break
    songs_list = albums[choice - 1][SONGS]

    print("Please choose your song:")
    for index, (track_number, song) in enumerate(songs_list, start=1):
        print(f"{index}: {song}")

    song_choice = read_choice()
    if song_choice is not None and 1 <= song_choice <= len(songs_list):
        print(f"Playing {songs_list[song_choice - 1][SONG_TITLE]}")
    else:
        print("That song number isn't valid.")

    print("=" * 40)
