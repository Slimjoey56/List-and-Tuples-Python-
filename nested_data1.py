"""Album catalogue shared by the nested-data and jukebox examples.

Structure: a list of albums. Each album is a tuple of
    (title, artist, year, songs)
and songs is a list of (track_number, song_title) tuples.

Keeping the data in one module means every script that imports it stays in sync.
"""

albums = [
    ("Welcome to my Nightmare", "Alice Cooper", 1975,
     [
         (1, "Welcome to my Nightmare"),
         (2, "Devil's Food"),
         (3, "The Black Widow"),
         (4, "Some Folks"),
         (5, "Only Women Bleed"),
     ]
     ),
    ("Bad Company", "Bad Company", 1974,
     [
         (1, "Can't Get Enough"),
         (2, "Rock Steady"),
         (3, "Ready for Love"),
         (4, "Don't Let Me Down"),
         (5, "Bad Company"),
         (6, "The Way I Choose"),
         (7, "Movin' On"),
         (8, "Seagull"),
     ]
     ),
    ("Nightflight", "Budgie", 1981,
     [
         (1, "I Turned to Stone"),
         (2, "Keeping a Rendezvous"),
         (3, "Reaper of the Glory"),
         (4, "She Used Me Up"),
     ]
     ),
    ("More Mayhem", "Imelda May", 2011,
     [
         (1, "Pulling the Rug"),
         (2, "Psycho"),
         (3, "Mayhem"),
         (4, "Kentish Town Waltz"),
     ]
     ),
]

# Positions inside an album tuple and a song tuple. Named constants make
# lookups like album[SONGS] far easier to read than album[3].
TITLE, ARTIST, YEAR, SONGS = 0, 1, 2, 3
TRACK_NUMBER, SONG_TITLE = 0, 1
