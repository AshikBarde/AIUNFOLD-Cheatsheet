# Recipe 24: GitHub Repository Stats Fetcher

## 🎯 The Problem
Fetch public stats (stars, forks, issues) for any GitHub repo.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **GitHub API** | `https://api.github.com/repos/facebook/react` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Owner (`facebook`), Repo (`react`)
2. **API CALL**: Fetch repo data
3. **EXTRACT**: `stargazers_count`, `forks_count`, `open_issues_count`, `language`, `description`
4. **OUTPUT**: Stats card

## 🍽️ The Result
```
📦 facebook/react
⭐ 220k | 🍴 45k | 🐛 1.2k open issues | JavaScript
"A declarative, efficient, and flexible JavaScript library for building UIs"
```
