import requests
import os
from dotenv import load_dotenv
from tools import download_img, get_lyrics


def get_artists_data(genius_token):
    url = 'https://api.genius.com/artists/16775/songs'
    headers = {
        'Authorization': f'Bearer {genius_token}',
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    response = response.json()['response']
    songs = response['songs']

    for song in songs:
        name_song = song['full_title']
        artist_names = song['artist_names']
        text_url = song['url']
        img_url = song['header_image_url']
        print(f' Название: {name_song}\n Музыкант: {artist_names}\n Ссылка на текст: {text_url}\n Ссылка на изображение: {img_url}\n')
        download_img(artist_names, name_song, img_url)
        get_lyrics(artist_names, name_song, text_url)


def main():
    load_dotenv()
    genius_token = os.getenv('GENIUS_TOKEN')
    get_artists_data(genius_token)


if __name__ == '__mane__':
    main()
