# Recipe 10: Asteroid Tracker (Near Earth Objects)

## 🎯 The Problem
Track asteroids passing near Earth this week—their size, velocity, and closest approach.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **NASA NeoWs** | 1,000 requests/hour | [api.nasa.gov](https://api.nasa.gov/) |

**Endpoint**: `https://api.nasa.gov/neo/rest/v1/feed?start_date=2026-02-05&end_date=2026-02-12&api_key={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Date range (max 7 days)
2. **FETCH** feed for date range
3. **PARSE** response: `near_earth_objects` is keyed by date
4. **EXTRACT** each asteroid:
   - `name`, `id`, `estimated_diameter.meters.estimated_diameter_max`
   - `is_potentially_hazardous_asteroid` (boolean!)
   - `close_approach_data[0].miss_distance.kilometers`
   - `close_approach_data[0].relative_velocity.kilometers_per_hour`
5. **SORT** by miss distance or size
6. **OUTPUT**: Asteroid report with hazard warnings

## 🍽️ The Result
```
☄️ ASTEROID WATCH: Feb 5-12, 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total Objects: 47

⚠️ POTENTIALLY HAZARDOUS:
1. (2026 AB) - 450m diameter
   Closest: Feb 7 @ 1.2 million km
   Speed: 45,000 km/h

✅ SAFE PASSAGES:
2. (2026 CD) - 85m diameter
   Closest: Feb 8 @ 5.8 million km
   Speed: 28,000 km/h
```

## 🔑 Getting Your Key
1. Go to api.nasa.gov
2. Sign up with email
3. Use key or DEMO_KEY for testing
