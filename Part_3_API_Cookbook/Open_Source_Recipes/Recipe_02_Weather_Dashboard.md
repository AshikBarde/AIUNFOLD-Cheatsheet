# Recipe 02: Real-Time Weather Dashboard

## 🎯 The Problem
Build a weather dashboard showing current conditions and 7-day forecast for any city.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Nominatim** | `https://nominatim.openstreetmap.org/search?q=Delhi&format=json` |
| **Open-Meteo** | `https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.20&current_weather=true&daily=temperature_2m_max,temperature_2m_min` |

## 📋 The Logic (Step by Step)
1. **INPUT**: City name → `"Delhi"`
2. **GEOCODE**: Call Nominatim → Extract `lat` and `lon`
3. **WEATHER**: Call Open-Meteo with coordinates
4. **EXTRACT** current: `temperature`, `windspeed`, `weathercode`
5. **EXTRACT** daily: Arrays of `time`, `temperature_2m_max`, `temperature_2m_min`
6. **DECODE** weathercode: 0=Clear, 1-3=Cloudy, 61-65=Rain, 71-77=Snow
7. **OUTPUT**: Current temp + 7-day table

## 🍽️ The Result
```
Delhi: 28°C, Partly Cloudy
Thu: ⬆32° ⬇18° | Fri: ⬆31° ⬇17° | Sat: ⬆30° ⬇19°
```
