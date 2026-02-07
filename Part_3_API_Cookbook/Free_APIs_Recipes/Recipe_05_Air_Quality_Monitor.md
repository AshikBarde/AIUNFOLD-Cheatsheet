# Recipe 05: Air Quality Monitor

## 🎯 The Problem
Build a health-focused app that shows real-time air quality index (AQI) and pollution levels.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **OpenWeatherMap Air Pollution** | 1,000 calls/day | [openweathermap.org/api](https://openweathermap.org/api) |

**Endpoint**: `https://api.openweathermap.org/data/2.5/air_pollution?lat=28.61&lon=77.20&appid={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: City name (needs geocoding first) or coordinates
2. **GEOCODE** city to lat/lon using OpenWeatherMap Geocoding API
3. **FETCH** air pollution data with coordinates
4. **EXTRACT**: `list[0].main.aqi` (1-5 scale) and `list[0].components`
5. **MAP** AQI: 1=Good, 2=Fair, 3=Moderate, 4=Poor, 5=Very Poor
6. **COMPONENTS**: CO, NO, NO2, O3, SO2, PM2.5, PM10, NH3
7. **OUTPUT**: AQI with health recommendations

## 🍽️ The Result
```
🌬️ AIR QUALITY - NEW DELHI
━━━━━━━━━━━━━━━━━━━━━━━━━━
AQI Level: 4 (POOR) 😷
PM2.5: 85 µg/m³ (Unhealthy)
PM10: 120 µg/m³ (Moderate)
O3: 45 µg/m³ (Good)

⚠️ Health Advisory: Sensitive groups should limit outdoor activity.
```

## 🔑 Getting Your Key
1. Sign up at openweathermap.org
2. Go to API Keys section
3. Generate a new key (takes 10 mins to activate)
