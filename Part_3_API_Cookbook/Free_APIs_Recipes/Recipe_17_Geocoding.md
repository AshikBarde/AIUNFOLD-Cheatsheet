# Recipe 17: Geocoding & Reverse Geocoding

## 🎯 The Problem
Convert addresses to coordinates (geocoding) and coordinates to addresses (reverse geocoding).

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **OpenCage Geocoding** | 2,500 requests/day | [opencagedata.com](https://opencagedata.com/) |

**Geocode**: `https://api.opencagedata.com/geocode/v1/json?q=Connaught+Place+Delhi&key={KEY}`
**Reverse**: `https://api.opencagedata.com/geocode/v1/json?q=28.6315+77.2167&key={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Address OR Coordinates
2. **DETECT** input type: If contains numbers with decimal → reverse, else → forward
3. **FETCH** geocoding result
4. **EXTRACT**:
   - Forward: `results[0].geometry.lat`, `results[0].geometry.lng`
   - Reverse: `results[0].formatted` (full address)
   - Both: `results[0].components` (city, state, country, postcode)
5. **BONUS**: Get timezone, currency, country code from `annotations`
6. **OUTPUT**: Location details

## 🍽️ The Result
```
📍 GEOCODING RESULT
━━━━━━━━━━━━━━━━━━
Input: "Connaught Place, Delhi"

Coordinates: 28.6315, 77.2167
Full Address: Connaught Place, New Delhi, Delhi 110001, India

Additional Info:
• Timezone: Asia/Kolkata (UTC+5:30)
• Currency: INR (₹)
• Country Code: IN
```

## 🔑 Getting Your Key
1. Sign up at opencagedata.com
2. Generate API key from dashboard
3. 2,500 free requests/day
