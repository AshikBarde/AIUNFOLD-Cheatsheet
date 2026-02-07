# Recipe 14: Weather Alerts System

## 🎯 The Problem
Build an alert system that notifies when severe weather (storms, heatwaves, etc.) is expected.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **OpenWeatherMap One Call** | 1,000 calls/day | [openweathermap.org](https://openweathermap.org/api) |

**Endpoint**: `https://api.openweathermap.org/data/3.0/onecall?lat=28.61&lon=77.20&exclude=minutely&appid={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: City name or coordinates
2. **GEOCODE** if needed (city → lat/lon)
3. **FETCH** One Call API (includes alerts)
4. **CHECK** `alerts[]` array for active warnings
5. **EXTRACT** each alert:
   - `sender_name`, `event`, `description`
   - `start`, `end` (Unix timestamps)
6. **ALSO CHECK** hourly/daily for thresholds:
   - Temp > 40°C or < 5°C
   - Wind > 50 km/h
   - Rain > 50mm
7. **OUTPUT**: Alert summary

## 🍽️ The Result
```
⚠️ WEATHER ALERTS - NEW DELHI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔴 ACTIVE ALERT:
Heat Wave Warning
Issued by: India Meteorological Department
Valid: Feb 5, 10:00 → Feb 7, 18:00
"Temperature expected to exceed 44°C. Avoid outdoor activities..."

🟡 FORECAST WARNINGS:
• Tomorrow: High of 43°C (Extreme Heat)
• Feb 8: Thunderstorm likely (80% chance)
```

## 🔑 Getting Your Key
1. Sign up at openweathermap.org
2. Subscribe to One Call API 3.0 (free tier available)
3. Copy API key from dashboard
