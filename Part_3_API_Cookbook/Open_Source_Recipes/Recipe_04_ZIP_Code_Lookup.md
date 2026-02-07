# Recipe 04: ZIP Code Information Lookup

## 🎯 The Problem
Enter a ZIP/postal code, get the city, state, and country.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Zippopotam** | `https://api.zippopotam.us/in/110001` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Country code (`in`) + ZIP (`110001`)
2. **API CALL**: `GET https://api.zippopotam.us/in/110001`
3. **EXTRACT**: `places[0].place name`, `places[0].state`, `country`
4. **OUTPUT**: Location details

## 🍽️ The Result
```
110001 → New Delhi, Delhi, India
```
