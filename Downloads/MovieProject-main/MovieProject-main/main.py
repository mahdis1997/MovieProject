import requests


def search_series(series_name):
    url = f"https://api.tvmaze.com/search/shows?q={series_name}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data

    except requests.exceptions.RequestException as e:
        print(f"API connection failed: {e}")
        return []



series_name = input("Enter series name: ")
def get_min_rating():
    try:
        min_rating = float(input("Enter Rate: "))
    except ValueError:
        print("Invalid number")
        min_rating = 0
    return min_rating

min_rating = get_min_rating()
data = search_series(series_name)

def filter_series(data, min_rating):
    results=[]
    for item in data:
        name = item["show"]["name"]
        rating = item["show"]["rating"]["average"]
        genres = item["show"]["genres"]
        language = item["show"]["language"]

        if rating is not None and rating >= min_rating:
            results.append(item)
            print(f" {name}, {rating}, {genres}, {language}")

    
    return results
results = filter_series(data, min_rating)
print(len(results))