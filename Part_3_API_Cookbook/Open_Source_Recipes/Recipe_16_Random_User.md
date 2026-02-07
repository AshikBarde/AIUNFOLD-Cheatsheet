# Recipe 16: Random User Profile Generator

## 🎯 The Problem
Generate fake user profiles for testing registration forms or databases.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **RandomUser** | `https://randomuser.me/api/?results=5&nat=in` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Number of users (5), Nationality (in = India)
2. **API CALL**: Returns array of fake users
3. **EXTRACT** each: `name.first`, `name.last`, `email`, `picture.medium`, `location.city`
4. **OUTPUT**: List of profiles

## 🍽️ The Result
```
1. Priya Sharma | priya.sharma@example.com | Delhi | [Avatar]
2. Rahul Patel | rahul.patel@example.com | Mumbai | [Avatar]
```
