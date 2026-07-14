import requests
import json
import config

headers = {
    'Authorization': f'Bearer {config.APIKEY}'
}

file_to_search = "name = 'saca_exercise_7'"

res = requests.get(f'https://www.googleapis.com/drive/v3/files', headers=headers, params={"q": file_to_search}) # added params

json_respons = json.loads(res.content)


with open("google_api_bonus.json", 'w') as fp:
    json.dump(json_respons, fp, indent=4)


