import requests
from datetime import datetime

def get_time(url):
    response = requests.get(url, headers=headers)

    response.raise_for_status()

    data = response.json()["data"]

    record = data["record"]

    final_time = record["results"]["stats"]["finaltime"]

    return final_time

base = "https://ch.tetr.io/api"

cactus = "/users/cactusemoji/summaries/40l"

tentier = "/users/tentier/summaries/40l"

user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

headers = {
    "User-Agent": user_agent
}

cactus_time = get_time(base + cactus)

tentier_time = get_time(base + tentier)

cactus_datetime = datetime.fromtimestamp(cactus_time/1000)

tentier_datetime = datetime.fromtimestamp(tentier_time/1000)

print("cactus:", cactus_datetime.strftime('%M:%S.%f'))

print("tentier", tentier_datetime.strftime('%M:%S.%f'))

print((cactus_datetime - tentier_datetime).total_seconds(), "s difference", sep="")