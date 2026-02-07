# Recipe 22: Public Holiday Checker

## 🎯 The Problem
Check if today (or any date) is a public holiday in a country.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Nager.Date** | `https://date.nager.at/api/v3/PublicHolidays/2026/IN` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Year (2026), Country code (IN)
2. **API CALL**: Fetch all holidays for year
3. **FILTER**: Find today's date in the list
4. **OUTPUT**: Holiday name or "Not a holiday"

## 🍽️ The Result
```
2026-01-26: Republic Day (India) 🇮🇳
2026-08-15: Independence Day
```
