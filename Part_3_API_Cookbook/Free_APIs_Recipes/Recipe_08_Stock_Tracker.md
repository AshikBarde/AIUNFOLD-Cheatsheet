# Recipe 08: Stock Market Tracker

## 🎯 The Problem
Track real-time stock prices, daily changes, and historical data for any company.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Alpha Vantage** | 5 requests/min, 500/day | [alphavantage.co/support](https://www.alphavantage.co/support/#api-key) |

**Endpoint**: `https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=RELIANCE.BSE&apikey={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Stock symbol (e.g., "RELIANCE.BSE" for Indian stocks, "AAPL" for US)
2. **FETCH** global quote for real-time data
3. **EXTRACT** from `Global Quote`:
   - `01. symbol`, `02. open`, `03. high`, `04. low`, `05. price`
   - `06. volume`, `07. latest trading day`
   - `09. change`, `10. change percent`
4. **COLOR CODE**: Green if change > 0, Red if < 0
5. **OUTPUT**: Stock card with price movement

## 🍽️ The Result
```
📈 STOCK: RELIANCE.BSE
━━━━━━━━━━━━━━━━━━━━━━
Current Price: ₹2,456.80
Day Change: +₹34.50 (+1.42%) 🟢

Open: ₹2,422.30 | High: ₹2,468.00 | Low: ₹2,415.00
Volume: 12,345,678
Last Updated: 2026-02-05
```

## 🔑 Getting Your Key
1. Go to alphavantage.co
2. Click "Get Free API Key"
3. Enter email and receive key instantly
