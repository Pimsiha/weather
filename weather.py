import requests

API_KEY = "your_api_key_here"  # 🔁 Replace this with your OpenWeatherMap API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # Celsius
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"\n🌆 City: {data['name']}")
        print(f"🌡 Temperature: {data['main']['temp']}°C")
        print(f"⛅ Weather: {data['weather'][0]['description'].capitalize()}")
        print(f"💧 Humidity: {data['main']['humidity']}%")
        print(f"💨 Wind Speed: {data['wind']['speed']} m/s")
    else:
        print("❌ Error: Could not retrieve weather data.")
        print("Details:", data.get("message", "Unknown error"))

# Menu loop
while True:
    city = input("\nEnter city name (or 'exit' to quit): ")
    if city.lower() == 'exit':
        break
    get_weather(city)