# Recipe 05: IP Geolocation Security Checker

## 🎯 The Problem
Detect user's IP and show location, ISP, and whether they're using a VPN.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **IPify** | `https://api.ipify.org?format=json` |
| **IP-API** | `http://ip-api.com/json/{IP}?fields=66846719` |

## 📋 The Logic (Step by Step)
1. **GET IP**: Call IPify → `ip` = "203.192.210.45"
2. **ANALYZE**: Call IP-API with that IP
3. **EXTRACT**: `city`, `country`, `isp`, `proxy`, `hosting`, `mobile`
4. **RISK LEVEL**: If `proxy=true` or `hosting=true` → "VPN Detected"
5. **OUTPUT**: Location + Security flags

## 🍽️ The Result
```
IP: 203.192.210.45 | Delhi, India | ISP: Jio | VPN: ❌ No | Mobile: ✅ Yes
```
