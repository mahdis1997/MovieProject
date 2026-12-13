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
