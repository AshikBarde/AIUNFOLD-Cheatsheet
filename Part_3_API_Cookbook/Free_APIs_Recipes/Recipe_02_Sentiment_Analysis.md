# Recipe 02: Sentiment Analysis Bot

## 🎯 The Problem
Analyze the emotional tone (positive/negative/neutral) of customer reviews, tweets, or any text.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **HuggingFace Inference API** | 30,000 requests/month | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |

**Endpoint**: `https://api-inference.huggingface.co/models/cardiffnlp/twitter-roberta-base-sentiment`

## 📋 The Logic (Step by Step)
1. **INPUT**: Text to analyze (review, tweet, comment)
2. **POST** to sentiment model with `{"inputs": "I love this product!"}`
3. **PARSE** response: Array of labels with scores
4. **MAP** labels: LABEL_0=Negative, LABEL_1=Neutral, LABEL_2=Positive
5. **OUTPUT**: Sentiment with confidence percentage

## 🍽️ The Result
```
Text: "This phone is absolutely amazing! Best purchase ever!"
Sentiment: POSITIVE (94.2% confidence)
```

## 🔑 Getting Your Key
1. Sign up at huggingface.co
2. Go to Settings → Access Tokens
3. Create a token with "read" permissions
