# Recipe 21: Podcast Search Engine

## 🎯 The Problem
Search and discover podcasts by topic, and get episode details with audio links.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Listen Notes** | 300 requests/month | [listennotes.com/api](https://www.listennotes.com/api/) |

**Endpoint**: `https://listen-api.listennotes.com/api/v2/search?q=technology&type=podcast`

## 📋 The Logic (Step by Step)
1. **INPUT**: Search query, Type (podcast/episode)
2. **BUILD URL** with options:
   - `q` - Search query
   - `type` - podcast or episode
   - `language` - en, hi, etc.
   - `len_min`, `len_max` - Episode duration filter
3. **HEADERS**: `X-ListenAPI-Key: {KEY}`
4. **EXTRACT** results:
   - Podcast: `title_original`, `publisher_original`, `total_episodes`, `image`
   - Episode: `title_original`, `audio`, `audio_length_sec`, `pub_date_ms`
5. **OUTPUT**: Podcast/episode cards with play links

## 🍽️ The Result
```
🎙️ PODCAST SEARCH: "technology"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Lex Fridman Podcast
   Publisher: Lex Fridman
   Episodes: 400+ | Language: English
   [Podcast Image]

2. Reply All
   Publisher: Gimlet Media
   Episodes: 180 | Language: English
   [Podcast Image]

Latest Episode from #1:
"#234: Interview with Elon Musk"
Duration: 3h 45m | Published: Jan 15, 2026
🔊 [Play Audio]
```

## 🔑 Getting Your Key
1. Sign up at listennotes.com/api
2. Get free tier: 300 requests/month
3. Copy API key from dashboard
