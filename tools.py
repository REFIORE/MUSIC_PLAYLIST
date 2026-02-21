import os
import requests
from bs4 import BeautifulSoup
from sanitize_filename import sanitize
from pathlib import Path


def download_img(artist_names, name_song, img_url):
    folder_path = f'songs/{artist_names}/images/{sanitize(name_song)}'
    extension = Path(img_url).suffix
    filename = f'{name_song}{extension}'
    file_path = os.path.join(folder_path, filename)
    os.makedirs(folder_path, exist_ok=True)

    response = requests.get(img_url)
    response.raise_for_status()

    with open(file_path, 'wb') as file:
        file.write(response.content)


def get_lyrics(artist_names, name_song, text_url):
    folder_path = f"songs/{artist_names}/lyrics/{sanitize(name_song)}"
    extension = Path(text_url).suffix
    filename = f'{name_song}{extension}'
    file_path = os.path.join(folder_path, filename)
    os.makedirs(folder_path, exist_ok=True)

    response = requests.get(text_url)
    response.raise_for_status()

    song_text = BeautifulSoup(response.text, 'lxml')
    song_text = song_text.select_one('.Lyrics__Container-sc-68a46031-1')
    try:
        song_text.select_one('.LyricsHeader__Container-sc-2ca6447a-1').decompose()
    except AttributeError:
        pass
    lyrics = song_text.get_text(separator="\n")

    with open(file_path, 'w', encoding="utf-8") as file:
        file.write(lyrics)
