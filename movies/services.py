import requests


def search_series(series_name):
    url = f"https://api.tvmaze.com/search/shows"

    try:
        response = requests.get(url,params={"q": series_name}, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data

    except requests.exceptions.RequestException as e:
        print(f"API connection failed: {e}")
        return []
    
def get_series_detail(series_id):
    url = f"https://api.tvmaze.com/shows/{series_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        return None
    
def get_series_cast(series_id):
    url = f"https://api.tvmaze.com/shows/{series_id}/cast"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"Cast API Error: {e}")
        return []

def get_series_episodes(series_id):
    url = f"https://api.tvmaze.com/shows/{series_id}/episodes"
    try:
        response=requests.get(url,timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Episodes API Error: {e}")
        return []

def group_episodes_by_season(episodes):
    seasons = {}

    for episode in episodes:
        season_number = episode["season"]

        if season_number not in seasons:
            seasons[season_number] = []

        seasons[season_number].append(episode)

    return seasons