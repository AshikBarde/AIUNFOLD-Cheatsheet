# Recipe 04: Movie Information Lookup

## 🎯 The Problem
Search for any movie and get detailed info: plot, ratings, cast, poster, and streaming availability.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **OMDB API** | 1,000 requests/day | [omdbapi.com/apikey.aspx](https://www.omdbapi.com/apikey.aspx) |

**Endpoint**: `https://www.omdbapi.com/?t=Inception&apikey={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Movie title (e.g., "Inception")
2. **BUILD URL**: `?t={title}&apikey={key}` for title search
3. **ALTERNATIVE**: `?i=tt1375666` for IMDB ID search
4. **FETCH** and check `Response` field: "True" or "False"
5. **EXTRACT**: `Title`, `Year`, `Rated`, `Runtime`, `Genre`, `Director`, `Actors`, `Plot`, `Poster`, `imdbRating`, `BoxOffice`
6. **OUTPUT**: Formatted movie card

## 🍽️ The Result
```
🎬 INCEPTION (2010)
━━━━━━━━━━━━━━━━━━━━━━
Rating: PG-13 | 148 min | Sci-Fi, Action, Thriller
Director: Christopher Nolan
Cast: Leonardo DiCaprio, Joseph Gordon-Levitt, Elliot Page

Plot: A thief who steals corporate secrets through dream-sharing 
technology is given the task of planting an idea...

⭐ IMDB: 8.8/10 | 💰 Box Office: $292,576,195
[Poster Image URL]
```

## 🔑 Getting Your Key
1. Go to omdbapi.com/apikey.aspx
2. Select FREE tier (1,000 daily limit)
3. Enter email and activate via link
