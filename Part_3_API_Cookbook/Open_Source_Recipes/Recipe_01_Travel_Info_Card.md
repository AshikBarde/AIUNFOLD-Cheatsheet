# Recipe 01: Travel Info Card Generator

## 🎯 The Problem
Generate a printable info card for any country containing capital, currency, languages, flag, and population—useful for travel planning.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **REST Countries** | `https://restcountries.com/v3.1/name/japan` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Ask user for country name → `"Japan"`
2. **API CALL**: `GET https://restcountries.com/v3.1/name/Japan`
3. **EXTRACT** from `response[0]`:
   - `name.official` → "Japan"
   - `capital[0]` → "Tokyo"
   - `population` → 125836021
   - `currencies` → {"JPY": {"name": "Japanese yen"}}
   - `languages` → {"jpn": "Japanese"}
   - `flags.png` → URL to flag image
4. **FORMAT** population: `125836021` → `"125.8 million"`
5. **OUTPUT**: Print or save as HTML/PDF card

## 🍽️ The Result
A clean info card showing: 🇯🇵 Japan | Capital: Tokyo | Pop: 125.8M | Currency: JPY | Language: Japanese
