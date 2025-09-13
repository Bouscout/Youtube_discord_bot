

import csv
import random
def get_random_song(csv_file_path):
    """
    Select a random song from a CSV file and return the artist name and song name.
    
    Args:
        csv_file_path (str): Path to the CSV file.
    
    Returns:
        str: A string in the format "Artist Name - Song Name".
    """
    with open(csv_file_path, mode='r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter='\t')

        songs = list(reader)
    
    if len(songs) < 2:
        return "No songs found in the file!"
    
    # Skip the header if present (assuming first row is header)
    random_song = random.choice(songs[1:])
    song_raw_string = random_song[0]
    song_packed_list = song_raw_string.split(",")
    song_name = song_packed_list[1]
    artist_name = song_packed_list[2]
    return f"{artist_name} {song_name}"


playlist_name = "playlist/anim_playlist.csv"
print("song is : ", get_random_song(playlist_name))