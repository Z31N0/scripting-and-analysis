import requests
import json
import config

headers = {
    'Authorization': f'Bearer {config.APIKEY}'
}

res = requests.get('https://www.googleapis.com/drive/v3/files', headers=headers)

json_respons = json.loads(res.content)


with open("my_google_drive_files.json", 'w') as fp:
    json.dump(json_respons, fp, indent=4)


