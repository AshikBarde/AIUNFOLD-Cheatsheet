# 🍳 The Master Cookbook
## 25 Real-World Projects Using Only Open Public APIs

---

> **🚨 Important**: Every API in this cookbook is **100% free** and requires **zero authentication**. You can test any endpoint right now by pasting it into your browser.

---

# 📍 Section 1: Location & Travel (5 Recipes)

---

## Recipe 01: Travel Info Card Generator

### 🎯 The Problem
Generate a printable info card for any country containing capital, currency, languages, flag, and population—useful for travel planning.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **REST Countries** | `https://restcountries.com/v3.1/name/japan` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Ask user for country name → `"Japan"`
2. **API CALL**: `GET https://restcountries.com/v3.1/name/Japan`
3. **EXTRACT** from `response[0]`:
   - `name.official` → "Japan"
   - `capital[0]` → "Tokyo"
   - `population` → 125836021
   - `currencies` → {"JPY": {"name": "Japanese yen"}}
   - `languages` → {"jpn": "Japanese"}
   - `flags.png` → URL to flag image
4. **FORMAT** population: `125836021` → `"125.8 million"`
5. **OUTPUT**: Print or save as HTML/PDF card

### 🍽️ The Result
A clean info card showing: 🇯🇵 Japan | Capital: Tokyo | Pop: 125.8M | Currency: JPY | Language: Japanese

---

## Recipe 02: Real-Time Weather Dashboard

### 🎯 The Problem
Build a weather dashboard showing current conditions and 7-day forecast for any city.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Nominatim** | `https://nominatim.openstreetmap.org/search?q=Delhi&format=json` |
| **Open-Meteo** | `https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.20&current_weather=true&daily=temperature_2m_max,temperature_2m_min` |

### 📋 The Logic (Step by Step)
1. **INPUT**: City name → `"Delhi"`
2. **GEOCODE**: Call Nominatim → Extract `lat` and `lon`
3. **WEATHER**: Call Open-Meteo with coordinates
4. **EXTRACT** current: `temperature`, `windspeed`, `weathercode`
5. **EXTRACT** daily: Arrays of `time`, `temperature_2m_max`, `temperature_2m_min`
6. **DECODE** weathercode: 0=Clear, 1-3=Cloudy, 61-65=Rain, 71-77=Snow
7. **OUTPUT**: Current temp + 7-day table

### 🍽️ The Result
```
Delhi: 28°C, Partly Cloudy
Thu: ⬆32° ⬇18° | Fri: ⬆31° ⬇17° | Sat: ⬆30° ⬇19°
```

---

## Recipe 03: Currency Converter with Trend Analysis

### 🎯 The Problem
Convert currency and show if the rate is better or worse than 30 days ago.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Frankfurter** | `https://api.frankfurter.app/latest?from=USD&to=INR` |
| **Frankfurter (Historical)** | `https://api.frankfurter.app/2026-01-06?from=USD&to=INR` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Amount (500), From (USD), To (INR)
2. **CURRENT RATE**: Call `/latest` → `rates.INR` = 83.45
3. **CALCULATE**: `500 × 83.45` = ₹41,725
4. **HISTORICAL**: Call with date 30 days ago → `rates.INR` = 83.12
5. **TREND**: `(83.45 - 83.12) / 83.12 × 100` = +0.4%
6. **INTERPRET**: Rate went UP → INR weakened → You get more rupees now
7. **OUTPUT**: Conversion + Trend indicator

### 🍽️ The Result
```
500 USD = ₹41,725 INR | Rate: 83.45 | 📈 +0.4% vs last month
```

---

## Recipe 04: ZIP Code Information Lookup

### 🎯 The Problem
Enter a ZIP/postal code, get the city, state, and country.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Zippopotam** | `https://api.zippopotam.us/in/110001` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Country code (`in`) + ZIP (`110001`)
2. **API CALL**: `GET https://api.zippopotam.us/in/110001`
3. **EXTRACT**: `places[0].place name`, `places[0].state`, `country`
4. **OUTPUT**: Location details

### 🍽️ The Result
```
110001 → New Delhi, Delhi, India
```

---

## Recipe 05: IP Geolocation Security Checker

### 🎯 The Problem
Detect user's IP and show location, ISP, and whether they're using a VPN.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **IPify** | `https://api.ipify.org?format=json` |
| **IP-API** | `http://ip-api.com/json/{IP}?fields=66846719` |

### 📋 The Logic (Step by Step)
1. **GET IP**: Call IPify → `ip` = "203.192.210.45"
2. **ANALYZE**: Call IP-API with that IP
3. **EXTRACT**: `city`, `country`, `isp`, `proxy`, `hosting`, `mobile`
4. **RISK LEVEL**: If `proxy=true` or `hosting=true` → "VPN Detected"
5. **OUTPUT**: Location + Security flags

### 🍽️ The Result
```
IP: 203.192.210.45 | Delhi, India | ISP: Jio | VPN: ❌ No | Mobile: ✅ Yes
```

---

# 📚 Section 2: Knowledge & Education (5 Recipes)

---

## Recipe 06: University Search & Export Tool

### 🎯 The Problem
Search universities by country and export to CSV for research.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Hipolabs Universities** | `http://universities.hipolabs.com/search?country=Germany&name=technical` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Country (`Germany`), Name filter (`technical`)
2. **API CALL**: Build URL with params
3. **PARSE**: Loop through JSON array
4. **EXTRACT** each: `name`, `web_pages[0]`, `domains[0]`
5. **DISPLAY**: Formatted list
6. **EXPORT**: Write to CSV file

### 🍽️ The Result
```
Found 23 universities matching "technical" in Germany
📌 Technical University of Munich - https://www.tum.de/ (@tum.de)
📌 TU Berlin - https://www.tu-berlin.de/ (@tu-berlin.de)
[Exported to germany_universities.csv]
```

---

## Recipe 07: Smart Dictionary with Audio

### 🎯 The Problem
Look up a word and get definition, phonetics, and audio pronunciation.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Free Dictionary API** | `https://api.dictionaryapi.dev/api/v2/entries/en/serendipity` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Word (`serendipity`)
2. **API CALL**: Append word to URL
3. **HANDLE 404**: If not found, show error
4. **EXTRACT**: `phonetic`, `phonetics[].audio`, `meanings[].partOfSpeech`, `meanings[].definitions[].definition`
5. **FIND AUDIO**: Loop phonetics until non-empty `audio` URL found
6. **OUTPUT**: Formatted card with play button

### 🍽️ The Result
```
📖 SERENDIPITY /ˌsɛrənˈdɪpɪti/
🔊 [Play Audio]
(noun) The occurrence of events by chance in a happy way.
```

---

## Recipe 08: Number Facts Trivia Generator

### 🎯 The Problem
Generate interesting trivia about any number, date, or year.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Numbers API** | `http://numbersapi.com/42/trivia` or `/random/year` or `/2/5/date` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Choose type (number/year/date/random)
2. **BUILD URL**: Based on type
3. **API CALL**: Response is plain TEXT (not JSON)
4. **OUTPUT**: Display the fact

### 🍽️ The Result
```
💡 42 is the answer to the Ultimate Question of Life, the Universe, and Everything.
```

---

## Recipe 09: Country Comparison Tool

### 🎯 The Problem
Compare two countries side-by-side on population, area, currency, languages.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **REST Countries** | `https://restcountries.com/v3.1/name/india` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Two countries (`India`, `Japan`)
2. **API CALLS**: Fetch both in parallel
3. **EXTRACT** for each: `population`, `area`, `capital`, `currencies`, `languages`, `borders`
4. **CALCULATE**: Density = population ÷ area
5. **COMPARE**: Which is larger? More populous?
6. **OUTPUT**: Side-by-side table

### 🍽️ The Result
```
                 🇮🇳 India    |  🇯🇵 Japan
Population:      1.4 billion  |  125.8 million
Area:            3.29M km²    |  377,975 km²
Capital:         New Delhi    |  Tokyo
Borders:         6 countries  |  0 (island)
```

---

## Recipe 10: Random Wikipedia Article Fetcher

### 🎯 The Problem
Fetch a random Wikipedia article summary for learning.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Wikipedia REST API** | `https://en.wikipedia.org/api/rest_v1/page/random/summary` |

### 📋 The Logic (Step by Step)
1. **API CALL**: GET random summary endpoint
2. **EXTRACT**: `title`, `extract`, `content_urls.desktop.page`
3. **OUTPUT**: Title + Summary + Link

### 🍽️ The Result
```
📰 Mahatma Gandhi
Indian lawyer and anti-colonial nationalist who employed nonviolent resistance...
🔗 https://en.wikipedia.org/wiki/Mahatma_Gandhi
```

---

# 🛠️ Section 3: Productivity & Tools (5 Recipes)

---

## Recipe 11: QR Code Generator

### 🎯 The Problem
Generate a QR code for any URL, text, or vCard contact.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **GoQR** | `https://api.qrserver.com/v1/create-qr-code/?size=300x300&data=HelloWorld` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Data to encode (URL, text, vCard string)
2. **URL-ENCODE** the data
3. **BUILD URL**: `?size=300x300&data={encoded_data}`
4. **OUTPUT**: The URL itself is an image. Embed as `<img>` or download.

### 🍽️ The Result
An image file (PNG) containing the QR code.

---

## Recipe 12: Placeholder Image Generator

### 🎯 The Problem
Generate random placeholder images for web mockups.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Picsum** | `https://picsum.photos/800/600` |
| **Placeholder.com** | `https://via.placeholder.com/400x300/FF5733/FFFFFF?text=Hello` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Width (800), Height (600), Type (photo/colored)
2. **BUILD URL**: Picsum for photos, Placeholder.com for colored boxes
3. **OUTPUT**: Embed URL in `<img src="...">` or download

### 🍽️ The Result
Random beautiful photo or colored box with custom text.

---

## Recipe 13: Lorem Ipsum Text Generator

### 🎯 The Problem
Generate placeholder text for design mockups.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Bacon Ipsum** | `https://baconipsum.com/api/?type=all-meat&paras=3&format=text` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Paragraphs (3), Style (meat/classic)
2. **API CALL**: Response is plain text
3. **OUTPUT**: Copy-pasteable filler text

### 🍽️ The Result
```
Bacon ipsum dolor amet pork loin ham hock filet mignon...
```

---

## Recipe 14: Name-Based Age/Gender/Nationality Predictor

### 🎯 The Problem
Predict demographics from a first name for personalization or research.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Agify** | `https://api.agify.io/?name=priya` |
| **Genderize** | `https://api.genderize.io/?name=priya` |
| **Nationalize** | `https://api.nationalize.io/?name=priya` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Name (`Priya`)
2. **3 API CALLS**: Each returns a prediction
3. **EXTRACT**: `age`, `gender` + probability, `country[0].country_id`
4. **OUTPUT**: Combined analysis

### 🍽️ The Result
```
Priya: Age ~32 | Female (98%) | Likely from: India 🇮🇳
```

---

## Recipe 15: Activity Suggestion Generator

### 🎯 The Problem
Get activity ideas filtered by participants, type, and budget.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Bored API** | `https://www.boredapi.com/api/activity?participants=2&type=recreational&price=0` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Participants (2), Type (recreational), Price (0 = free)
2. **BUILD URL** with query params
3. **EXTRACT**: `activity`, `type`, `participants`, `price`, `accessibility`
4. **INTERPRET**: 0=easy to 1=hard for accessibility
5. **OUTPUT**: Formatted suggestion

### 🍽️ The Result
```
🎲 "Have a photo session with friends"
Type: Recreational | People: 2 | Cost: Free 💸 | Difficulty: Easy ♿
```

---

# 🎭 Section 4: Fun & Creative (5 Recipes)

---

## Recipe 16: Random User Profile Generator

### 🎯 The Problem
Generate fake user profiles for testing registration forms or databases.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **RandomUser** | `https://randomuser.me/api/?results=5&nat=in` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Number of users (5), Nationality (in = India)
2. **API CALL**: Returns array of fake users
3. **EXTRACT** each: `name.first`, `name.last`, `email`, `picture.medium`, `location.city`
4. **OUTPUT**: List of profiles

### 🍽️ The Result
```
1. Priya Sharma | priya.sharma@example.com | Delhi | [Avatar]
2. Rahul Patel | rahul.patel@example.com | Mumbai | [Avatar]
```

---

## Recipe 17: Robotic Avatar Generator

### 🎯 The Problem
Generate unique robot avatars from any text (username, email, etc.).

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Robohash** | `https://robohash.org/johndoe.png?size=200x200` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Identifier string (username, email hash)
2. **BUILD URL**: `robohash.org/{identifier}.png`
3. **OPTIONS**: Add `?set=set2` for monsters, `?set=set3` for heads
4. **OUTPUT**: Unique image for that string (deterministic)

### 🍽️ The Result
Same input always produces the same robot—great for consistent avatars.

---

## Recipe 18: Color Palette Information Tool

### 🎯 The Problem
Get the name, RGB, and complementary colors for any hex code.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **The Color API** | `https://www.thecolorapi.com/id?hex=FF5733` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Hex code (`FF5733`)
2. **API CALL**: Append to URL
3. **EXTRACT**: `name.value`, `rgb`, `hsl`, `cmyk`
4. **OUTPUT**: Color card with all formats

### 🍽️ The Result
```
🎨 #FF5733 = "Orange Red"
RGB: 255, 87, 51 | HSL: 11°, 100%, 60%
```

---

## Recipe 19: Deck of Cards Simulator

### 🎯 The Problem
Simulate a card deck for games—shuffle, draw, track remaining cards.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Deck of Cards API** | `https://deckofcardsapi.com/api/deck/new/shuffle/` then `/draw/?count=2` |

### 📋 The Logic (Step by Step)
1. **CREATE DECK**: `GET /deck/new/shuffle/` → Returns `deck_id`
2. **DRAW CARDS**: `GET /deck/{deck_id}/draw/?count=2`
3. **EXTRACT** each card: `value`, `suit`, `image`
4. **TRACK**: API returns `remaining` count
5. **RESHUFFLE**: `GET /deck/{deck_id}/shuffle/`

### 🍽️ The Result
```
🃏 Drew: King of Hearts, 7 of Spades | Remaining: 50
```

---

## Recipe 20: ISS Location Tracker

### 🎯 The Problem
Track the International Space Station's current position in real-time.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Open Notify** | `http://api.open-notify.org/iss-now.json` |
| **Nominatim** | `https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json` |

### 📋 The Logic (Step by Step)
1. **GET POSITION**: Call ISS API → `iss_position.latitude`, `iss_position.longitude`
2. **REVERSE GEOCODE**: Call Nominatim with coords → Get nearest country/ocean
3. **OUTPUT**: Coordinates + Location name

### 🍽️ The Result
```
🛸 ISS is at: 45.32°N, -122.67°W | Over: Pacific Ocean
```

---

# 📊 Section 5: Data & Integration (5 Recipes)

---

## Recipe 21: Cryptocurrency Price Tracker

### 🎯 The Problem
Track Bitcoin, Ethereum, and other coin prices in real-time.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **CoinGecko** | `https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd,inr` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Coin IDs (`bitcoin,ethereum`), Currencies (`usd,inr`)
2. **API CALL**: Build query string
3. **EXTRACT**: `bitcoin.usd`, `bitcoin.inr`, `ethereum.usd`, etc.
4. **OUTPUT**: Price table

### 🍽️ The Result
```
BTC: $67,000 | ₹55,00,000
ETH: $3,500 | ₹2,90,000
```

---

## Recipe 22: Public Holiday Checker

### 🎯 The Problem
Check if today (or any date) is a public holiday in a country.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Nager.Date** | `https://date.nager.at/api/v3/PublicHolidays/2026/IN` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Year (2026), Country code (IN)
2. **API CALL**: Fetch all holidays for year
3. **FILTER**: Find today's date in the list
4. **OUTPUT**: Holiday name or "Not a holiday"

### 🍽️ The Result
```
2026-01-26: Republic Day (India) 🇮🇳
2026-08-15: Independence Day
```

---

## Recipe 23: Open Source License Lookup

### 🎯 The Problem
Get the full text and permissions of any OSS license.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **Choose a License API** | `https://api.github.com/licenses/mit` |

### 📋 The Logic (Step by Step)
1. **INPUT**: License key (`mit`, `apache-2.0`, `gpl-3.0`)
2. **API CALL**: GitHub licenses endpoint
3. **EXTRACT**: `name`, `description`, `permissions`, `conditions`, `limitations`, `body`
4. **OUTPUT**: License summary + full text

### 🍽️ The Result
```
MIT License
✅ Commercial use | ✅ Modification | ✅ Distribution
⚠️ Condition: Include copyright notice
```

---

## Recipe 24: GitHub Repository Stats Fetcher

### 🎯 The Problem
Fetch public stats (stars, forks, issues) for any GitHub repo.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **GitHub API** | `https://api.github.com/repos/facebook/react` |

### 📋 The Logic (Step by Step)
1. **INPUT**: Owner (`facebook`), Repo (`react`)
2. **API CALL**: Fetch repo data
3. **EXTRACT**: `stargazers_count`, `forks_count`, `open_issues_count`, `language`, `description`
4. **OUTPUT**: Stats card

### 🍽️ The Result
```
📦 facebook/react
⭐ 220k | 🍴 45k | 🐛 1.2k open issues | JavaScript
"A declarative, efficient, and flexible JavaScript library for building UIs"
```

---

## Recipe 25: NASA Astronomy Picture of the Day

### 🎯 The Problem
Display NASA's Astronomy Picture of the Day with explanation.

### 🥗 Ingredients
| API | Endpoint |
|-----|----------|
| **NASA APOD** | `https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY` |

### 📋 The Logic (Step by Step)
1. **API CALL**: DEMO_KEY is a free public key
2. **EXTRACT**: `title`, `explanation`, `url`, `hdurl`, `date`, `media_type`
3. **CHECK**: If `media_type` is "video", it's a YouTube link
4. **OUTPUT**: Image/video + description

### 🍽️ The Result
```
🚀 Spiral Galaxy NGC 1300
Date: 2026-02-05
[High-resolution image]
"NGC 1300 is considered to be prototypical of barred spiral galaxies..."
```

---

# 🏁 Appendix: Quick Reference

## All APIs Used (No Auth Required)

| API | Base URL | Use Case |
|-----|----------|----------|
| REST Countries | `restcountries.com/v3.1` | Country data |
| Open-Meteo | `api.open-meteo.com/v1` | Weather |
| Nominatim | `nominatim.openstreetmap.org` | Geocoding |
| Frankfurter | `api.frankfurter.app` | Currency |
| Zippopotam | `api.zippopotam.us` | ZIP codes |
| IPify | `api.ipify.org` | Get IP |
| IP-API | `ip-api.com` | IP geolocation |
| Universities | `universities.hipolabs.com` | Education |
| Dictionary | `api.dictionaryapi.dev` | Words |
| Numbers API | `numbersapi.com` | Trivia |
| Wikipedia | `en.wikipedia.org/api/rest_v1` | Articles |
| QR Server | `api.qrserver.com` | QR codes |
| Picsum | `picsum.photos` | Images |
| Bacon Ipsum | `baconipsum.com/api` | Lorem text |
| Agify/Genderize | `api.agify.io` | Name analysis |
| Bored API | `boredapi.com/api` | Activities |
| RandomUser | `randomuser.me/api` | Fake users |
| Robohash | `robohash.org` | Avatars |
| Color API | `thecolorapi.com` | Colors |
| Deck of Cards | `deckofcardsapi.com` | Card games |
| Open Notify | `api.open-notify.org` | ISS location |
| CoinGecko | `api.coingecko.com` | Crypto |
| Nager.Date | `date.nager.at/api` | Holidays |
| GitHub | `api.github.com` | Repos/Licenses |
| NASA APOD | `api.nasa.gov` | Space photos |

---

**Happy Cooking! 🧑‍🍳**
