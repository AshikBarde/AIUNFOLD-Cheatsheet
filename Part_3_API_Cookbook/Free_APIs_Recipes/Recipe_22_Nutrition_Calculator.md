# Recipe 22: Food & Nutrition Calculator

## 🎯 The Problem
Look up nutritional information (calories, protein, carbs, fat) for any food item.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **CalorieNinjas** | 10,000 requests/month | [calorieninjas.com/api](https://calorieninjas.com/api) |

**Endpoint**: `https://api.calorieninjas.com/v1/nutrition?query=1 cup rice`

## 📋 The Logic (Step by Step)
1. **INPUT**: Food description (e.g., "1 cup rice" or "100g chicken breast")
2. **HEADERS**: `X-Api-Key: {KEY}`
3. **FETCH** nutrition data
4. **PARSE** `items[]` array (may return multiple matches)
5. **EXTRACT** each item:
   - `name`, `serving_size_g`
   - `calories`, `protein_g`, `carbohydrates_total_g`, `fat_total_g`
   - `fiber_g`, `sugar_g`, `sodium_mg`, `cholesterol_mg`
6. **SUM** totals if multiple items
7. **OUTPUT**: Nutrition label

## 🍽️ The Result
```
🥗 NUTRITION INFO: "1 cup rice"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Food: White Rice (cooked)
Serving: 158g

┌─────────────────────────────┐
│  Calories:        205       │
│  Protein:         4.3g      │
│  Carbs:           44.5g     │
│  Fat:             0.4g      │
│  Fiber:           0.6g      │
│  Sugar:           0.1g      │
│  Sodium:          1.6mg     │
└─────────────────────────────┘
```

## 🔑 Getting Your Key
1. Sign up at calorieninjas.com
2. Get 10,000 free requests/month
3. Copy API key from dashboard
