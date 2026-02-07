# Recipe 23: Open Source License Lookup

## 🎯 The Problem
Get the full text and permissions of any OSS license.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Choose a License API** | `https://api.github.com/licenses/mit` |

## 📋 The Logic (Step by Step)
1. **INPUT**: License key (`mit`, `apache-2.0`, `gpl-3.0`)
2. **API CALL**: GitHub licenses endpoint
3. **EXTRACT**: `name`, `description`, `permissions`, `conditions`, `limitations`, `body`
4. **OUTPUT**: License summary + full text

## 🍽️ The Result
```
MIT License
✅ Commercial use | ✅ Modification | ✅ Distribution
⚠️ Condition: Include copyright notice
```
