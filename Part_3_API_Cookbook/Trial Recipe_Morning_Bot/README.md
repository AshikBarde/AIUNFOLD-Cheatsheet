# 🤖 Recipe 01: The Morning Briefing Bot

**Goal**: Build a script that grabs the **Weather** and a **Motivational Quote** and prints it for you.

## 🥣 Ingredients
1.  **Python** (Installed).
2.  **`requests` library**: The tool to make the API calls.
    *   Install it: `pip install requests`
3.  **Open-Meteo API**: For weather (Free, No Key).
4.  **ZenQuotes API**: For quotes (Free, No Key).

## 🍳 The Logic
1.  **GET** request to Open-Meteo -> Extract `temperature`.
2.  **GET** request to ZenQuotes -> Extract `q` (quote) and `a` (author).
3.  **Print** it nicely.

## 🏃‍♀️ How to Run
```bash
python morning_bot.py
```

## 🚀 Challenge
Can you change the coordinates in the script to find the weather for **New York**?
*   Hint: Search "New York Latitude/Longitude" on Google and update the `WEATHER_URL`.
