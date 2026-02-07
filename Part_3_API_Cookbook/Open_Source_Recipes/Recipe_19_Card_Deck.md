# Recipe 19: Deck of Cards Simulator

## 🎯 The Problem
Simulate a card deck for games—shuffle, draw, track remaining cards.

## 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Deck of Cards API** | `https://deckofcardsapi.com/api/deck/new/shuffle/` then `/draw/?count=2` |

## 📋 The Logic (Step by Step)
1. **CREATE DECK**: `GET /deck/new/shuffle/` → Returns `deck_id`
2. **DRAW CARDS**: `GET /deck/{deck_id}/draw/?count=2`
3. **EXTRACT** each card: `value`, `suit`, `image`
4. **TRACK**: API returns `remaining` count
5. **RESHUFFLE**: `GET /deck/{deck_id}/shuffle/`

## 🍽️ The Result
```
🃏 Drew: King of Hearts, 7 of Spades | Remaining: 50
```
