import time
import requests

USERNAMES = [
    "el0n musket",
    "nvrnia",
    "RxduR",
    "AY T0NE",
    "meowblud",
    "SuperLief",
    "reeselmao",
    "Cinpalla",
    "IM vital23",
    "Jwillah",
]

BASE_URL = "https://api.wiseoldman.net/v2/players"

HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "wom-updater-github-action"
}

def update_player(username: str):
    url = f"{BASE_URL}/{username}"
    response = requests.post(url, headers=HEADERS)

    if response.status_code == 200:
        print(f"✅ Updated {username}")
    else:
        print(f"⚠️ {username} -> {response.status_code}: {response.text}")

def main():
    for i, username in enumerate(USERNAMES, start=1):
        print(f"[{i}/{len(USERNAMES)}] Updating {username}")
        update_player(username)

        # sleep 60 seconds between users (except after last)
        if i < len(USERNAMES):
            time.sleep(60)

if __name__ == "__main__":
    main()
