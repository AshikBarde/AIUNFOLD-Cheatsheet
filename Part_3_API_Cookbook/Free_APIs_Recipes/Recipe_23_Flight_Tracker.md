# Recipe 23: Flight Status Tracker

## 🎯 The Problem
Track real-time flight status, delays, and arrival/departure information.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **AviationStack** | 100 requests/month | [aviationstack.com](https://aviationstack.com/) |

**Endpoint**: `https://api.aviationstack.com/v1/flights?access_key={KEY}&flight_iata=AI101`

## 📋 The Logic (Step by Step)
1. **INPUT**: Flight number (e.g., "AI101") or route (departure/arrival airports)
2. **BUILD URL** with filters:
   - `flight_iata` - Flight number
   - `dep_iata` - Departure airport code
   - `arr_iata` - Arrival airport code
   - `flight_status` - scheduled, active, landed, cancelled
3. **FETCH** flight data
4. **EXTRACT**:
   - `flight.iata`, `airline.name`
   - `departure.airport`, `departure.scheduled`, `departure.actual`
   - `arrival.airport`, `arrival.scheduled`, `arrival.estimated`
   - `flight_status`
5. **CALCULATE** delay: actual - scheduled
6. **OUTPUT**: Flight status card

## 🍽️ The Result
```
✈️ FLIGHT STATUS: AI101
━━━━━━━━━━━━━━━━━━━━━━━
Airline: Air India
Route: DEL → JFK

Status: IN FLIGHT 🟢

Departure (Delhi):
  Scheduled: 10:30 | Actual: 10:45
  ⚠️ Delayed by 15 minutes

Arrival (New York JFK):
  Scheduled: 16:00 | Estimated: 16:20
  Expected delay: 20 minutes
```

## 🔑 Getting Your Key
1. Sign up at aviationstack.com
2. Choose free tier (100 requests/month)
3. Copy access key from dashboard
