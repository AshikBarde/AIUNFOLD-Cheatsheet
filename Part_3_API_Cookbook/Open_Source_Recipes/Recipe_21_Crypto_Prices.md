# Recipe 21: Cryptocurrency Price Tracker

## 🎯 The Problem
Track Bitcoin, Ethereum, and other coin prices in real-time.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **CoinGecko** | `https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd,inr` |

## 📋 The Logic (Step by Step)
1. **INPUT**: Coin IDs (`bitcoin,ethereum`), Currencies (`usd,inr`)
2. **API CALL**: Build query string
3. **EXTRACT**: `bitcoin.usd`, `bitcoin.inr`, `ethereum.usd`, etc.
4. **OUTPUT**: Price table

## 🍽️ The Result
```
BTC: $67,000 | ₹55,00,000
ETH: $3,500 | ₹2,90,000
```
