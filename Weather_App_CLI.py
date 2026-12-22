import requests

print("WELCOME TO WEATHER APP")

city = input("Enter city name: ")

url = "https://geocoding-api.open-meteo.com/v1/search"

location = requests.get(url, params={
    "name": city,
    "count": 1
}).json()

if "results" in location:

    latitude = location["results"][0]["latitude"]
    longitude = location["results"][0]["longitude"]

    url = "https://api.open-meteo.com/v1/forecast"

    weather = requests.get(url, params={
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }).json()

    current = weather["current"]

    print("\n----- WEATHER REPORT -----")
    print("City:", city)
    print("Temperature:", current["temperature_2m"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")
    print("Wind Speed:", current["wind_speed_10m"], "km/h")

else:
    print("City not found!")
