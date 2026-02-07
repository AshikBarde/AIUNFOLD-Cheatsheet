# Recipe 25: NASA Astronomy Picture of the Day

## 🎯 The Problem
Display NASA's Astronomy Picture of the Day with explanation.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **NASA APOD** | `https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY` |

## 📋 The Logic (Step by Step)
1. **API CALL**: DEMO_KEY is a free public key
2. **EXTRACT**: `title`, `explanation`, `url`, `hdurl`, `date`, `media_type`
3. **CHECK**: If `media_type` is "video", it's a YouTube link
4. **OUTPUT**: Image/video + description

## 🍽️ The Result
```
🚀 Spiral Galaxy NGC 1300
Date: 2026-02-05
[High-resolution image]
"NGC 1300 is considered to be prototypical of barred spiral galaxies..."
```
