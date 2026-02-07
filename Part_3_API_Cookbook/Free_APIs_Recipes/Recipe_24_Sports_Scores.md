# Recipe 24: Sports Scores & Fixtures

## 🎯 The Problem
Get live scores, upcoming fixtures, and standings for football, cricket, and other sports.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **TheSportsDB** | Free (no key) | [thesportsdb.com](https://www.thesportsdb.com/api.php) |

**Endpoint**: `https://www.thesportsdb.com/api/v1/json/3/eventsday.php?d=2026-02-05`

## 📋 The Logic (Step by Step)
1. **INPUT**: Date, League/Sport
2. **FETCH** events for the date
3. **EXTRACT**: `strEvent`, `strHomeTeam`, `strAwayTeam`, `intHomeScore`, `intAwayScore`
4. **OUTPUT**: Score card

## 🍽️ The Result
```
⚽ FOOTBALL SCORES - Feb 5, 2026
Man United 2 - 1 Chelsea [FT]
Arsenal 0 - 0 Liverpool [65']
```

## 🔑 Getting Your Key
TheSportsDB: Free tier available without key
