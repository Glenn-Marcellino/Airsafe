import requests

JAKARTA_AREAS = {
    "Central Jakarta": (-6.1862, 106.8341),
    "North Jakarta": (-6.1384, 106.8635),
    "South Jakarta": (-6.2615, 106.8106),
    "East Jakarta": (-6.2250, 106.9004),
    "West Jakarta": (-6.1683, 106.7588)
}


def get_air_quality(area):

    latitude, longitude = JAKARTA_AREAS[area]

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "pm2_5,pm10,carbon_monoxide,"
            "nitrogen_dioxide,sulphur_dioxide,ozone"
        ),
        "timezone": "Asia/Jakarta"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()["current"]

    return {
        "pm25": data["pm2_5"],
        "pm10": data["pm10"],
        "so2": data["sulphur_dioxide"],
        "co": data["carbon_monoxide"],
        "o3": data["ozone"],
        "no2": data["nitrogen_dioxide"],
        "time": data["time"]
    }