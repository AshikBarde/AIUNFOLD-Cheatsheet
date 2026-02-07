# Recipe 09: Country Comparison Tool

## 🎯 The Problem
Compare two countries side-by-side on population, area, currency, languages.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **REST Countries** | `https://restcountries.com/v3.1/name/india` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Two countries (`India`, `Japan`)
2. **API CALLS**: Fetch both in parallel
3. **EXTRACT** for each: `population`, `area`, `capital`, `currencies`, `languages`, `borders`
4. **CALCULATE**: Density = population ÷ area
5. **COMPARE**: Which is larger? More populous?
6. **OUTPUT**: Side-by-side table

## 🍽️ The Result
```
                 🇮🇳 India    |  🇯🇵 Japan
Population:      1.4 billion  |  125.8 million
Area:            3.29M km²    |  377,975 km²
Capital:         New Delhi    |  Tokyo
Borders:         6 countries  |  0 (island)
```
