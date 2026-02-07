# Recipe 06: University Search & Export Tool

## 🎯 The Problem
Search universities by country and export to CSV for research.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Hipolabs Universities** | `http://universities.hipolabs.com/search?country=Germany&name=technical` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Country (`Germany`), Name filter (`technical`)
2. **API CALL**: Build URL with params
3. **PARSE**: Loop through JSON array
4. **EXTRACT** each: `name`, `web_pages[0]`, `domains[0]`
5. **DISPLAY**: Formatted list
6. **EXPORT**: Write to CSV file

## 🍽️ The Result
```
Found 23 universities matching "technical" in Germany
📌 Technical University of Munich - https://www.tum.de/ (@tum.de)
📌 TU Berlin - https://www.tu-berlin.de/ (@tu-berlin.de)
[Exported to germany_universities.csv]
```
