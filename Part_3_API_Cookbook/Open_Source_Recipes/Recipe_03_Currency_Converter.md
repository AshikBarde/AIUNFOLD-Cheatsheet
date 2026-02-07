# Recipe 03: Currency Converter with Trend Analysis

## 🎯 The Problem
Convert currency and show if the rate is better or worse than 30 days ago.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Frankfurter** | `https://api.frankfurter.app/latest?from=USD&to=INR` |
| **Frankfurter (Historical)** | `https://api.frankfurter.app/2026-01-06?from=USD&to=INR` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Amount (500), From (USD), To (INR)
2. **CURRENT RATE**: Call `/latest` → `rates.INR` = 83.45
3. **CALCULATE**: `500 × 83.45` = ₹41,725
4. **HISTORICAL**: Call with date 30 days ago → `rates.INR` = 83.12
5. **TREND**: `(83.45 - 83.12) / 83.12 × 100` = +0.4%
6. **INTERPRET**: Rate went UP → INR weakened → You get more rupees now
7. **OUTPUT**: Conversion + Trend indicator

## 🍽️ The Result
```
500 USD = ₹41,725 INR | Rate: 83.45 | 📈 +0.4% vs last month
```
