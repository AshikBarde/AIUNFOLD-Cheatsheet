# Recipe 07: Smart Dictionary with Audio

## 🎯 The Problem
Look up a word and get definition, phonetics, and audio pronunciation.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Free Dictionary API** | `https://api.dictionaryapi.dev/api/v2/entries/en/serendipity` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Word (`serendipity`)
2. **API CALL**: Append word to URL
3. **HANDLE 404**: If not found, show error
4. **EXTRACT**: `phonetic`, `phonetics[].audio`, `meanings[].partOfSpeech`, `meanings[].definitions[].definition`
5. **FIND AUDIO**: Loop phonetics until non-empty `audio` URL found
6. **OUTPUT**: Formatted card with play button

## 🍽️ The Result
```
📖 SERENDIPITY /ˌsɛrənˈdɪpɪti/
🔊 [Play Audio]
(noun) The occurrence of events by chance in a happy way.
```
