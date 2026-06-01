import os
import requests
import json

from dotenv import load_dotenv

load_dotenv()

ya_token = os.getenv('YA_TOKEN')

def ya_disk_create_folder(ya_token: str, path: str) -> int:

    base_url = 'https://cloud-api.yandex.net'
    headers = {'Authorization': f'OAuth {ya_token}'}
    params = {'path': path}

    response = requests.put(f'{base_url}/v1/disk/resources',
                            params=params,
                            headers=headers)
    print(path)
    if response.status_code == 201:
        created_response = requests.get(f'{base_url}/v1/disk/resources',
                                        params=params,
                                        headers=headers)
        created_json = created_response.json()
        exist_folder = created_json["name"]
        print(exist_folder)
        if path == exist_folder:
            return created_response.status_code

    return response.status_code

print(ya_disk_create_folder(ya_token, 'Rere'))

