# Recipe 12: Placeholder Image Generator

## 🎯 The Problem
Generate random placeholder images for web mockups.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Picsum** | `https://picsum.photos/800/600` |
| **Placeholder.com** | `https://via.placeholder.com/400x300/FF5733/FFFFFF?text=Hello` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Width (800), Height (600), Type (photo/colored)
2. **BUILD URL**: Picsum for photos, Placeholder.com for colored boxes
3. **OUTPUT**: Embed URL in `<img src="...">` or download

## 🍽️ The Result
Random beautiful photo or colored box with custom text.
