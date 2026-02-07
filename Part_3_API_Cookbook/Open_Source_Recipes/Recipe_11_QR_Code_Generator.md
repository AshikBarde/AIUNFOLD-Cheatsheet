# Recipe 11: QR Code Generator

## 🎯 The Problem
Generate a QR code for any URL, text, or vCard contact.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **GoQR** | `https://api.qrserver.com/v1/create-qr-code/?size=300x300&data=HelloWorld` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Data to encode (URL, text, vCard string)
2. **URL-ENCODE** the data
3. **BUILD URL**: `?size=300x300&data={encoded_data}`
4. **OUTPUT**: The URL itself is an image. Embed as `<img>` or download.

## 🍽️ The Result
An image file (PNG) containing the QR code.
