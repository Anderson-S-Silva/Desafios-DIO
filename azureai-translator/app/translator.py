import os
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("AZURE_KEY")
endpoint = os.getenv("AZURE_ENDPOINT")
region = os.getenv("AZURE_REGION")

def translate_text(text, to_language='en'):
    path = '/translate?api-version=3.0'
    params = f'&to={to_language}'
    constructed_url = endpoint + path + params
    headers = {
        'Ocp-Apim-Subscription-Key': key,
        'Ocp-Apim-Subscription-Region': region,
        'Content-type': 'application/json'
    }
    body = [{'text': text}]
    response = requests.post(constructed_url, headers=headers, json=body)
    response.raise_for_status()
    result = response.json()
    return result[0]['translations'][0]['text']
