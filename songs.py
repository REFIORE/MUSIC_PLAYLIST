
import requests
import os
import argparse
from dotenv import load_dotenv
from tools import download_img, get_lyrics


def get_song_data(args, genius_token):
    song_url = f'https://api.genius.com/songs/{args.id}'
    headers = {
        'Authorization': f'Bearer {genius_token}',
    }
    response = requests.get(song_url, headers=headers)
    response.raise_for_status()
    response = response.json()['response']
    song = response['song']

    name_song = song['title']
    artist_names = song['artist_names']
    text_url = song['url']
    img_url = song['header_image_url']
    release_date = song['release_date_for_display']
    print(f' Название: {name_song}\n Музыкант: {artist_names}\n Ссылка на текст: {text_url}\n Ссылка на изображение: {img_url}\n Дата выхода: {release_date}\n')
    download_img(artist_names, name_song, img_url)
    get_lyrics(artist_names, name_song, text_url)


def main():
    parser = argparse.ArgumentParser(description="Выводит данные песни по id", default='378195')
    parser.add_argument("-i", "--id", help="Нужный id")
    args = parser.parse_args()

    load_dotenv()
    genius_token = os.getenv('GENIUS_TOKEN')
    get_song_data(args, genius_token)


if __name__ == '__mane__':
    main()
