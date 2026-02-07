# Recipe 15: Activity Suggestion Generator

## 🎯 The Problem
Get activity ideas filtered by participants, type, and budget.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Bored API** | `https://www.boredapi.com/api/activity?participants=2&type=recreational&price=0` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Participants (2), Type (recreational), Price (0 = free)
2. **BUILD URL** with query params
3. **EXTRACT**: `activity`, `type`, `participants`, `price`, `accessibility`
4. **INTERPRET**: 0=easy to 1=hard for accessibility
5. **OUTPUT**: Formatted suggestion

## 🍽️ The Result
```
🎲 "Have a photo session with friends"
Type: Recreational | People: 2 | Cost: Free 💸 | Difficulty: Easy ♿
```
