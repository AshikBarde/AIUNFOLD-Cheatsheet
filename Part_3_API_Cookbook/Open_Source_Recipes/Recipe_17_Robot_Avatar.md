# Recipe 17: Robotic Avatar Generator

## 🎯 The Problem
Generate unique robot avatars from any text (username, email, etc.).

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Robohash** | `https://robohash.org/johndoe.png?size=200x200` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Identifier string (username, email hash)
2. **BUILD URL**: `robohash.org/{identifier}.png`
3. **OPTIONS**: Add `?set=set2` for monsters, `?set=set3` for heads
4. **OUTPUT**: Unique image for that string (deterministic)

## 🍽️ The Result
Same input always produces the same robot—great for consistent avatars.
