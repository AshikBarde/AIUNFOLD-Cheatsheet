# Recipe 16: Image Recognition Classifier

## 🎯 The Problem
Upload an image and identify objects, scenes, or content within it using AI.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **HuggingFace Inference API** | 30,000 requests/month | [huggingface.co](https://huggingface.co/settings/tokens) |

**Endpoint**: `https://api-inference.huggingface.co/models/google/vit-base-patch16-224`

## 📋 The Logic (Step by Step)
1. **INPUT**: Image file (JPG/PNG)
2. **READ** image as binary
3. **POST** to model endpoint with image in body
4. **HEADERS**: 
   - `Authorization: Bearer {TOKEN}`
   - `Content-Type: application/octet-stream`
5. **PARSE** response: Array of `[{label, score}, ...]`
6. **OUTPUT**: Top 5 predictions with confidence

## 🍽️ The Result
```
🖼️ IMAGE ANALYSIS
━━━━━━━━━━━━━━━━━
File: photo.jpg

Detected Objects:
1. Golden Retriever (92.4%)
2. Dog (87.1%)
3. Labrador Retriever (45.2%)
4. Pet (38.9%)
5. Animal (35.1%)
```

## 🔑 Getting Your Key
1. Sign up at huggingface.co
2. Go to Settings → Access Tokens
3. Create token with "read" access

## 💡 Alternative Models
- `microsoft/resnet-50` - General classification
- `facebook/detr-resnet-50` - Object detection with bounding boxes
