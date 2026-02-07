# Recipe 20: Spelling & Grammar Checker

## 🎯 The Problem
Check text for spelling errors, grammar issues, and writing style improvements.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **LanguageTool API** | 20 requests/min (no key for small use) | [languagetool.org/http-api](https://languagetool.org/http-api/) |

**Endpoint**: `https://api.languagetool.org/v2/check`

## 📋 The Logic (Step by Step)
1. **INPUT**: Text to check
2. **POST** to check endpoint:
   ```
   POST /v2/check
   Content-Type: application/x-www-form-urlencoded
   
   text=This are a test.&language=en-US
   ```
3. **PARSE** response `matches[]` array
4. **EXTRACT** each issue:
   - `message` - Description of the issue
   - `offset`, `length` - Position in text
   - `replacements[]` - Suggested fixes
   - `rule.issueType` - Grammar, spelling, style, etc.
5. **HIGHLIGHT** errors in original text
6. **OUTPUT**: Corrected text + explanations

## 🍽️ The Result
```
✏️ GRAMMAR CHECK
━━━━━━━━━━━━━━━
Original: "This are a test."

Issues Found: 1
❌ Position 5-8: "are" → "is"
   Reason: The verb 'are' does not agree with the subject 'This'.

Corrected: "This is a test."
```

## 🔑 Getting Your Key
- Basic use: No key needed (20 requests/min limit)
- Higher limits: Register at languagetool.org for API access
