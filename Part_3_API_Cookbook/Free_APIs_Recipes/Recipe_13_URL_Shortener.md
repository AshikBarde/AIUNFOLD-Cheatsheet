# Recipe 13: URL Shortener Service

## 🎯 The Problem
Build a URL shortening tool like bit.ly—create, track, and manage short links.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Rebrandly** | 500 links/month, 5000 clicks | [rebrandly.com](https://www.rebrandly.com/) |
| **Bitly** | 1,000 links/month | [bitly.com](https://bitly.com/) |

**Endpoint (Rebrandly)**: `https://api.rebrandly.com/v1/links`

## 📋 The Logic (Step by Step)
1. **INPUT**: Long URL to shorten
2. **PREPARE** POST request headers:
   - `Content-Type: application/json`
   - `apikey: {YOUR_KEY}`
3. **SEND** body: `{"destination": "https://example.com/very/long/url"}`
4. **EXTRACT**: `shortUrl`, `id`, `destination`, `createdAt`
5. **OUTPUT**: Shortened URL

## 🍽️ The Result
```
🔗 URL SHORTENER
━━━━━━━━━━━━━━━━
Original: https://example.com/very/long/path/to/resource?param=value
Shortened: https://rebrand.ly/abc123

Created: 2026-02-05 15:30
Link ID: xyz789 (use for analytics)
```

## 🔑 Getting Your Key
1. Sign up at rebrandly.com
2. Go to Account → API Key
3. Generate and copy your key
