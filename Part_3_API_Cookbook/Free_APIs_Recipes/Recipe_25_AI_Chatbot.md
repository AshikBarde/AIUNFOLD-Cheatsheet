# Recipe 25: AI Chatbot with Context

## 🎯 The Problem
Build a conversational chatbot that maintains context across multiple messages.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Google Gemini** | Free tier available | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) |

**Endpoint**: `https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={KEY}`

## 📋 The Logic (Step by Step)
1. **SETUP**: Maintain conversation history array
2. **INPUT**: User message
3. **APPEND** user message to history
4. **POST** to Gemini API with full history as `contents[]`
5. **EXTRACT**: `candidates[0].content.parts[0].text`
6. **APPEND** AI response to history
7. **OUTPUT**: Display response
8. **LOOP**: Repeat from step 2

## 🍽️ The Result
```
🤖 AI CHAT
━━━━━━━━━━
You: What is Python?
AI: Python is a high-level programming language...

You: How do I install it?
AI: Based on our discussion about Python, you can install it by...
```

## 🔑 Getting Your Key
1. Go to aistudio.google.com/apikey
2. Create new API key
3. Free tier: 15 RPM, 1M tokens/day
