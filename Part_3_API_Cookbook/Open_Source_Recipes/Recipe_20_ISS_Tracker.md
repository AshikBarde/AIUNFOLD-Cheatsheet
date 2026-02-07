# Recipe 20: ISS Location Tracker

## 🎯 The Problem
Track the International Space Station's current position in real-time.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Open Notify** | `http://api.open-notify.org/iss-now.json` |
| **Nominatim** | `https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json` |

## 📋 The Logic (Step by Step)
1. **GET POSITION**: Call ISS API → `iss_position.latitude`, `iss_position.longitude`
2. **REVERSE GEOCODE**: Call Nominatim with coords → Get nearest country/ocean
3. **OUTPUT**: Coordinates + Location name

## 🍽️ The Result
```
🛸 ISS is at: 45.32°N, -122.67°W | Over: Pacific Ocean
```
