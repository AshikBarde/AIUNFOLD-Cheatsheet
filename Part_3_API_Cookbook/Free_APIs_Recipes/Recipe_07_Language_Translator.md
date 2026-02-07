# Recipe 07: Language Translator

## 🎯 The Problem
Build a translation tool that converts text between 100+ languages.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **LibreTranslate** | Self-hosted free, or use public instances | [libretranslate.com](https://libretranslate.com/) |
| **MyMemory Translation** | 5,000 chars/day (no key needed for basic) | [mymemory.translated.net](https://mymemory.translated.net/doc/spec.php) |

**Endpoint (MyMemory)**: `https://api.mymemory.translated.net/get?q=Hello&langpair=en|hi`

## 📋 The Logic (Step by Step)
1. **INPUT**: Text to translate, Source language, Target language
2. **FORMAT** langpair: `{source}|{target}` (e.g., "en|hi" for English to Hindi)
3. **URL-ENCODE** the query text
4. **FETCH** translation
5. **EXTRACT**: `responseData.translatedText`
6. **OUTPUT**: Original + Translated text

## 🍽️ The Result
```
🌐 TRANSLATOR
━━━━━━━━━━━━━
Original (English): "Hello, how are you?"
Translated (Hindi): "नमस्ते, आप कैसे हैं?"
```

## 🔑 Getting Your Key
- MyMemory: No key needed for basic use (5,000 chars/day)
- For higher limits: Register at mymemory.translated.net
- LibreTranslate: Free self-hosted, or paid cloud
