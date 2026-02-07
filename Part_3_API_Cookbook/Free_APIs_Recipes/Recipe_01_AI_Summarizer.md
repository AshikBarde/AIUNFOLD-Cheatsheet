# Recipe 01: AI Text Summarizer

## 🎯 The Problem
Build a tool that takes a long article or document and generates a concise summary using AI.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **HuggingFace Inference API** | 30,000 requests/month | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |

**Endpoint**: `https://api-inference.huggingface.co/models/facebook/bart-large-cnn`

## 📋 The Logic (Step by Step)
1. **INPUT**: Long text or article content
2. **PREPARE** request with Authorization header: `Bearer {YOUR_TOKEN}`
3. **POST** to summarization model endpoint with `{"inputs": "your long text..."}`
4. **EXTRACT**: `[0].summary_text` from response
5. **OUTPUT**: Display condensed summary

## 🍽️ The Result
```
Original: 2000 words article about climate change...
Summary: "Climate change poses significant global challenges. Scientists report 
rising temperatures affecting ecosystems worldwide. Immediate action is needed..."
```

## 🔑 Getting Your Key
1. Sign up at huggingface.co
2. Go to Settings → Access Tokens
3. Create a new token with "read" permissions
