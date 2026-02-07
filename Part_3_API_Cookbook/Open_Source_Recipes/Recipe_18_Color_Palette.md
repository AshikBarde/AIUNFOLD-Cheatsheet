# Recipe 18: Color Palette Information Tool

## 🎯 The Problem
Get the name, RGB, and complementary colors for any hex code.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **The Color API** | `https://www.thecolorapi.com/id?hex=FF5733` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Hex code (`FF5733`)
2. **API CALL**: Append to URL
3. **EXTRACT**: `name.value`, `rgb`, `hsl`, `cmyk`
4. **OUTPUT**: Color card with all formats

## 🍽️ The Result
```
🎨 #FF5733 = "Orange Red"
RGB: 255, 87, 51 | HSL: 11°, 100%, 60%
```
