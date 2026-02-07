# Recipe 18: Book Search & Info

## 🎯 The Problem
Search for books by title, author, or ISBN and get details like synopsis, cover, and publication info.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Google Books API** | 1,000 requests/day | [console.cloud.google.com](https://console.cloud.google.com/) |

**Endpoint**: `https://www.googleapis.com/books/v1/volumes?q=atomic+habits&key={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Search query (title, author, ISBN)
2. **BUILD URL**: 
   - By title: `?q=intitle:atomic+habits`
   - By author: `?q=inauthor:james+clear`
   - By ISBN: `?q=isbn:9780735211292`
3. **FETCH** search results
4. **EXTRACT** from `items[]`:
   - `volumeInfo.title`, `volumeInfo.authors[]`
   - `volumeInfo.description`, `volumeInfo.pageCount`
   - `volumeInfo.publishedDate`, `volumeInfo.publisher`
   - `volumeInfo.imageLinks.thumbnail`
   - `volumeInfo.industryIdentifiers[]` (ISBN)
5. **OUTPUT**: Book card with cover

## 🍽️ The Result
```
📚 BOOK SEARCH: "atomic habits"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📖 Atomic Habits
Author: James Clear
Published: 2018 by Avery
Pages: 320

ISBN-13: 9780735211292
[Cover Image URL]

Description: "The #1 New York Times bestseller. Over 10 million copies sold.
Tiny Changes, Remarkable Results. No matter your goals, Atomic Habits 
offers a proven framework for improving—every day..."
```

## 🔑 Getting Your Key
1. Create project in Google Cloud Console
2. Enable Books API
3. Create API Key under Credentials
