import certifi
import os

os.environ['SSL_CERT_FILE'] = certifi.where()

import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd
import matplotlib.pyplot as plt
import re
import mysql.connector

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id='9a7c4c7dd62b45ffb5266fcaa57144f5',          
    client_secret='3dcc89b0c3564215aad777904d18ea0e',
    redirect_uri='http://127.0.0.1:8888/callback',  
    scope='user-read-private',
    show_dialog=True
))

db_config={
    'host': 'localhost',
    'user':'root',
    'password': 'System',
    'database': 'spotify'
}

connection = mysql.connector.connect(**db_config)
cursor = connection.cursor()

track_url=" https://open.spotify.com/track/0tgVpDi06FyKpA1z0VMD4v "


track_id = re.search (r'track/([a-zA-Z0-9]+)',track_url).group(1)

track = sp.track(track_id, market='IN')

track_data={
    'Track Name':track['name'],
    'Artist':track['artists'][0]['name'],
    'Album':track['album']['name'],
    'Popularity':track['popularity'],
    'Duration(minutes)': track['duration_ms'] /60000
}

insert_query= """
INSERT INTO tracks (track_name, artist, album, popularity, duration_minutes)
VALUES (%s, %s, %s, %s, %s)
"""
values = (
    track_data['Track Name'],
    track_data['Artist'],
    track_data['Album'],
    track_data['Popularity'],
    track_data['Duration(minutes)']
)

cursor.execute(insert_query, values)
connection.commit()

print(f"Track '{track_data['Track Name']}' by {track_data['Artist']} inserted into the database!")

cursor.close()
connection.close()