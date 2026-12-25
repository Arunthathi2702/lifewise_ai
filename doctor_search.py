import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"


def search_doctors(specialty, location):
    headers = {
        "User-Agent": "LIFEWISE-AI/1.0 contact: lifewise-local-app"
    }

    try:
        geo = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={
                "q": location,
                "format": "json",
                "limit": 1
            },
            headers=headers,
            timeout=15
        )
        geo.raise_for_status()
        places = geo.json()

        if not places:
            return {"error": "Location not found.", "results": []}

        lat = float(places[0]["lat"])
        lon = float(places[0]["lon"])

        query = f"""
        [out:json][timeout:25];
        (
          node["amenity"="doctors"](around:12000,{lat},{lon});
          way["amenity"="doctors"](around:12000,{lat},{lon});
          node["healthcare"="doctor"](around:12000,{lat},{lon});
          way["healthcare"="doctor"](around:12000,{lat},{lon});
          node["amenity"="clinic"](around:12000,{lat},{lon});
          way["amenity"="clinic"](around:12000,{lat},{lon});
        );
        out center tags;
        """

        response = requests.post(
            OVERPASS_URL,
            data={"data": query},
            headers=headers,
            timeout=35
        )
        response.raise_for_status()

        results = []
        for item in response.json().get("elements", []):
            tags = item.get("tags", {})
            name = tags.get("name", "Unnamed healthcare listing")
            listed_specialty = tags.get("healthcare:speciality", "")
            if specialty.lower() not in ("any", "general", ""):
                if listed_specialty and specialty.lower() not in listed_specialty.lower():
                    continue

            results.append({
                "name": name,
                "type": tags.get("healthcare", tags.get("amenity", "Healthcare")),
                "specialty": listed_specialty or "Not specified in map data",
                "address": ", ".join(filter(None, [
                    tags.get("addr:street"),
                    tags.get("addr:city"),
                    tags.get("addr:postcode")
                ])) or "Address not listed",
                "phone": tags.get("phone", "Not listed"),
                "website": tags.get("website", ""),
                "map": (
                    f"https://www.openstreetmap.org/{item['type']}/{item['id']}"
                )
            })

        return {
            "location": places[0].get("display_name", location),
            "results": results[:30],
            "notice": "Confirm the doctor's specialty, registration, clinic hours and appointment availability directly with the provider."
        }

    except requests.RequestException:
        return {
            "error": "Doctor search is temporarily unavailable. Please try again later.",
            "results": []
        }