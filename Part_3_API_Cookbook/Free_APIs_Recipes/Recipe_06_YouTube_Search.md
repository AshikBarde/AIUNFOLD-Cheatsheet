# Recipe 06: YouTube Video Search

## 🎯 The Problem
Search YouTube programmatically and get video details, thumbnails, and statistics.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **YouTube Data API v3** | 10,000 units/day | [console.cloud.google.com](https://console.cloud.google.com/) |

**Endpoint**: `https://www.googleapis.com/youtube/v3/search?part=snippet&q=python+tutorial&key={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Search query (e.g., "python tutorial")
2. **BUILD URL** with `part=snippet`, `type=video`, `maxResults=10`
3. **FETCH** search results
4. **EXTRACT** each item: `id.videoId`, `snippet.title`, `snippet.channelTitle`, `snippet.publishedAt`, `snippet.thumbnails.medium.url`
5. **OPTIONAL**: Get view counts via `/videos?part=statistics&id={videoId}`
6. **OUTPUT**: List of videos with links

## 🍽️ The Result
```
🎥 YOUTUBE SEARCH: "python tutorial"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. "Python Tutorial for Beginners" - Programming with Mosh
   🔗 youtube.com/watch?v=_uQrJ0TkZlc
   📅 Published: 2 years ago | 👁️ 25M views

2. "Learn Python in 1 Hour" - TechWorld with Nana
   🔗 youtube.com/watch?v=kqtD5dpn9C8
   📅 Published: 1 year ago | 👁️ 8M views
```

## 🔑 Getting Your Key
1. Go to Google Cloud Console
2. Create a new project
3. Enable "YouTube Data API v3"
4. Create credentials → API Key
