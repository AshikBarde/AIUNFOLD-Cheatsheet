# Recipe 12: Screenshot Generator

## 🎯 The Problem
Capture screenshots of any website programmatically for previews, monitoring, or archiving.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **ScreenshotOne** | 100 screenshots/month | [screenshotone.com](https://screenshotone.com/) |

**Endpoint**: `https://api.screenshotone.com/take?access_key={KEY}&url=https://example.com&viewport_width=1920&viewport_height=1080`

## 📋 The Logic (Step by Step)
1. **INPUT**: URL to screenshot
2. **BUILD URL** with options:
   - `viewport_width`, `viewport_height` - Screen size
   - `full_page=true` - Capture entire scrollable page
   - `format=png` or `webp` or `jpg`
   - `delay=2` - Wait for JS to load
3. **FETCH** image directly (returns binary)
4. **SAVE** to file or display
5. **OUTPUT**: Screenshot image file

## 🍽️ The Result
A high-resolution PNG/WEBP image of the target website, exactly as it would appear in a browser.

## 🔑 Getting Your Key
1. Sign up at screenshotone.com
2. Get 100 free screenshots/month
3. Copy API access key from dashboard

## 💡 Alternatives
- **ApiFlash**: 100 free/month at apiflash.com
- **ScreenshotAPI**: 100 free/month at screenshotapi.net
