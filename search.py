import requests
import os
import argparse
from dotenv import load_dotenv
from tools import download_img, get_lyrics


def get_song_via_request(args, genius_token):
    search_url = f'https://api.genius.com/search?q={args.name}'
    headers = {
        'Authorization': f'Bearer {genius_token}',
    }
    response = requests.get(search_url, headers=headers)
    response.raise_for_status()
    response = response.json()
    hits = response['response']['hits']
    for hit in hits:
        print('\n Название: ', hit['result']['title'], '\n Музыкант: ', hit['result']['artist_names'], '\n Ссылка на текст: ', hit['result']['url'], '\n Ссылка на изображение: ', hit['result']['header_image_url'], '\n Дата выхода: ', hit['result']['release_date_for_display'])
        download_img()
        get_lyrics()


def main():
    parser = argparse.ArgumentParser(description="Выводит данные по названию песни или артиста")
    parser.add_argument("-n", "--name", help="Название песни или артиста", default='Kendrick Lamar', required=True)
    args = parser.parse_args()

    load_dotenv()
    genius_token = os.getenv('GENIUS_TOKEN')
    get_song_via_request(args, genius_token)


if __name__ == '__mane__':
    main()
