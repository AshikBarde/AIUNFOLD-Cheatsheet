# Recipe 14: Name-Based Age/Gender/Nationality Predictor

## 🎯 The Problem
Predict demographics from a first name for personalization or research.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Agify** | `https://api.agify.io/?name=priya` |
| **Genderize** | `https://api.genderize.io/?name=priya` |
| **Nationalize** | `https://api.nationalize.io/?name=priya` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Name (`Priya`)
2. **3 API CALLS**: Each returns a prediction
3. **EXTRACT**: `age`, `gender` + probability, `country[0].country_id`
4. **OUTPUT**: Combined analysis

## 🍽️ The Result
```
Priya: Age ~32 | Female (98%) | Likely from: India 🇮🇳
```
