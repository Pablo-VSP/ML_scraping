import requests
from config.settings import GOOGLE_MAPS_API_KEY

URL = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"

def search_places(lat, lon):

    params = {
        "location": f"{lat},{lon}",
        "radius": 1500,
        "type": "establishment",
        "key": GOOGLE_MAPS_API_KEY
    }

    r = requests.get(URL, params=params)

    return r.json()


def parse_results(data):

    companies = []

    for place in data.get("results", []):

        companies.append({
            "name": place["name"],
            "address": place.get("vicinity"),
            "rating": place.get("rating"),
            "lat": place["geometry"]["location"]["lat"],
            "lng": place["geometry"]["location"]["lng"],
            "place_id": place["place_id"]
        })

    return companies