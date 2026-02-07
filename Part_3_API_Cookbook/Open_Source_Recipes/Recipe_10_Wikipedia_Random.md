# Recipe 10: Random Wikipedia Article Fetcher

## 🎯 The Problem
Fetch a random Wikipedia article summary for learning.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Wikipedia REST API** | `https://en.wikipedia.org/api/rest_v1/page/random/summary` |

## 📋 The Logic (Step by Step)
1. **API CALL**: GET random summary endpoint
2. **EXTRACT**: `title`, `extract`, `content_urls.desktop.page`
3. **OUTPUT**: Title + Summary + Link

## 🍽️ The Result
```
📰 Mahatma Gandhi
Indian lawyer and anti-colonial nationalist who employed nonviolent resistance...
🔗 https://en.wikipedia.org/wiki/Mahatma_Gandhi
```
