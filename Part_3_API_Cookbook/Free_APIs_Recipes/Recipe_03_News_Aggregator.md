# Recipe 03: News Aggregator Dashboard

## 🎯 The Problem
Build a personalized news dashboard that pulls top headlines by category, country, or keyword.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **NewsAPI** | 100 requests/day | [newsapi.org/register](https://newsapi.org/register) |

**Endpoint**: `https://newsapi.org/v2/top-headlines?country=in&category=technology&apiKey={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Country (in), Category (technology/business/sports/health)
2. **BUILD URL** with query params and API key
3. **FETCH** headlines: Response contains `articles[]` array
4. **EXTRACT** each: `title`, `description`, `url`, `urlToImage`, `publishedAt`, `source.name`
5. **FORMAT** date: Convert ISO to readable format
6. **OUTPUT**: List of headlines with links

## 🍽️ The Result
```
📰 TOP TECH NEWS - INDIA
━━━━━━━━━━━━━━━━━━━━━━━━
1. "Google Launches New AI Features" - The Hindu (2 hours ago)
2. "Startup Raises $50M in Series B" - Economic Times (4 hours ago)
3. "India's Digital Push Accelerates" - Mint (6 hours ago)
```

## 🔑 Getting Your Key
1. Register at newsapi.org
2. Confirm your email
3. Copy API key from dashboard
