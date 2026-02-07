import requests
import datetime

# 1. Setup APIs
# For this demo, we use Open-Meteo (No Key) and ZenQuotes (No Key)
WEATHER_URL = "https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.20&current_weather=true" # Delhi Coordinates
QUOTE_URL = "https://zenquotes.io/api/random"

def get_weather():
    try:
        response = requests.get(WEATHER_URL)
        data = response.json()
        temp = data['current_weather']['temperature']
        return f"{temp}°C"
    except:
        return "Unknown Weather"

def get_quote():
    try:
        response = requests.get(QUOTE_URL)
        data = response.json()
        # API returns a list [ { "q": "quote", "a": "author" } ]
        quote = data[0]['q']
        author = data[0]['a']
        return f'"{quote}" - {author}'
    except:
        return "Keep pushing forward!"

def main():
    today = datetime.date.today()
    print(f"☀️ Morning Briefing for {today}")
    print("-" * 30)
    
    print(f"🌡️ Weather (Delhi): {get_weather()}")
    print("-" * 30)
    
    print(f"💡 Quote of the Day:")
    print(get_quote())
    print("-" * 30)
    print("Have a great workshop!")

if __name__ == "__main__":
    main()
