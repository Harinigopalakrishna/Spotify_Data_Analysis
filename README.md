#  Spotify Track Data Pipeline using Python & MySQL

##  Project Overview
This project extracts music track information from Spotify using the Spotify Web API and stores it into a MySQL database for further analysis. The system fetches track details like name, artist, album, popularity, and duration, then inserts the structured data into a database.

---

##  Tools & Technologies Used
- Python 
- Spotipy (Spotify Web API)
- MySQL Database
- Pandas
- Matplotlib
- Regular Expressions (re)
- Certifi (SSL handling)

---

##  API Authentication
Spotify API is accessed using:
- Client ID
- Client Secret
- Redirect URI
- OAuth authentication via `SpotifyOAuth`

Scope used:

##  Database Setup
MySQL database used:
- Database Name: `spotify`
- Table Name: `tracks`

### Table Structure:
```sql
CREATE TABLE tracks (
    track_name VARCHAR(255),
    artist VARCHAR(255),
    album VARCHAR(255),
    popularity INT,
    duration_minutes FLOAT
);
