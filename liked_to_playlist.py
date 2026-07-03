import os
from pathlib import Path

import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth
from spotipy.exceptions import SpotifyException


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI")

SCOPE = "user-library-read playlist-read-private playlist-modify-private playlist-modify-public"

PLAYLIST_NAME = "My Liked Songs Backup"


def check_env_values():
    if not CLIENT_ID or CLIENT_ID == "your_client_id_here":
        raise ValueError("SPOTIPY_CLIENT_ID is missing or still placeholder.")

    if not CLIENT_SECRET or CLIENT_SECRET == "your_client_secret_here":
        raise ValueError("SPOTIPY_CLIENT_SECRET is missing or still placeholder.")

    if not REDIRECT_URI:
        raise ValueError("SPOTIPY_REDIRECT_URI is missing.")

    print("Environment values loaded successfully.")


def create_spotify_client():
    return spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            redirect_uri=REDIRECT_URI,
            scope=SCOPE,
            cache_path=str(BASE_DIR / ".cache-liked-to-playlist"),
            show_dialog=True
        )
    )


def get_all_liked_tracks(sp):
    liked_track_uris = []
    limit = 50
    offset = 0

    while True:
        results = sp.current_user_saved_tracks(limit=limit, offset=offset)
        items = results.get("items", [])

        if not items:
            break

        for item in items:
            track = item.get("track")
            if track and track.get("uri"):
                liked_track_uris.append(track["uri"])

        offset += limit
        print(f"Collected {len(liked_track_uris)} liked songs...")

    return list(dict.fromkeys(liked_track_uris))


def find_playlist_by_name(sp, playlist_name):
    limit = 50
    offset = 0

    while True:
        results = sp.current_user_playlists(limit=limit, offset=offset)
        playlists = results.get("items", [])

        if not playlists:
            break

        for playlist in playlists:
            if playlist["name"].strip().lower() == playlist_name.strip().lower():
                return playlist

        offset += limit

    return None


def get_existing_playlist_tracks(sp, playlist_id):
    existing_uris = set()
    limit = 100
    offset = 0

    while True:
        results = sp.playlist_items(
            playlist_id,
            limit=limit,
            offset=offset,
            fields="items(track(uri)),next"
        )

        items = results.get("items", [])

        if not items:
            break

        for item in items:
            track = item.get("track")
            if track and track.get("uri"):
                existing_uris.add(track["uri"])

        if not results.get("next"):
            break

        offset += limit

    return existing_uris


def add_tracks_in_batches(sp, playlist_id, track_uris):
    batch_size = 100

    for i in range(0, len(track_uris), batch_size):
        batch = track_uris[i:i + batch_size]
        sp.playlist_add_items(playlist_id, batch)
        print(f"Added {i + len(batch)} / {len(track_uris)} songs")


def main():
    try:
        check_env_values()

        sp = create_spotify_client()

        user = sp.current_user()
        print(f"Logged in as: {user.get('display_name', 'Unknown User')}")
        print(f"Spotify user ID: {user['id']}")

        print("Fetching liked songs...")
        liked_tracks = get_all_liked_tracks(sp)

        print(f"Total unique liked songs: {len(liked_tracks)}")

        print(f"Searching playlist: {PLAYLIST_NAME}")
        playlist = find_playlist_by_name(sp, PLAYLIST_NAME)

        if not playlist:
            print(f"Playlist not found: {PLAYLIST_NAME}")
            print("Create this playlist manually in Spotify first, then run again.")
            return

        playlist_id = playlist["id"]
        print(f"Found playlist: {playlist['name']}")

        print("Checking existing songs in playlist...")
        existing_tracks = get_existing_playlist_tracks(sp, playlist_id)

        tracks_to_add = [
            uri for uri in liked_tracks
            if uri not in existing_tracks
        ]

        print(f"Already in playlist: {len(existing_tracks)}")
        print(f"New songs to add: {len(tracks_to_add)}")

        if not tracks_to_add:
            print("No new songs to add. Playlist is already updated.")
            return

        print("Adding liked songs to playlist...")
        add_tracks_in_batches(sp, playlist_id, tracks_to_add)

        print("Done!")
        print(f"Total songs added now: {len(tracks_to_add)}")
        print(f"Open playlist: {playlist['external_urls']['spotify']}")

    except SpotifyException as e:
        print("Spotify API error occurred.")
        print(f"Status code: {e.http_status}")
        print(f"Error message: {e}")

        if e.http_status == 403:
            print("\n403 Forbidden fix:")
            print("1. Add your Spotify email in Developer Dashboard -> App -> Settings -> User Management.")
            print("2. Delete the cache file and login again.")
            print("3. Make sure your scope has playlist-modify-private and playlist-modify-public.")
            print("4. Make sure you are modifying your own playlist.")

    except Exception as e:
        print("Error occurred.")
        print(e)


if __name__ == "__main__":
    main()
