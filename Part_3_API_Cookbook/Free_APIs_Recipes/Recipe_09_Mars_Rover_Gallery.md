# Recipe 09: Mars Rover Photo Gallery

## 🎯 The Problem
Browse real photos taken by NASA's Mars rovers (Curiosity, Opportunity, Spirit).

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **NASA Mars Rover Photos** | 1,000 requests/hour | [api.nasa.gov](https://api.nasa.gov/) |

**Endpoint**: `https://api.nasa.gov/mars-photos/api/v1/rovers/curiosity/photos?sol=1000&api_key={KEY}`

## 📋 The Logic (Step by Step)
1. **INPUT**: Rover name (curiosity/opportunity/spirit), Sol (Martian day) or Earth date
2. **BUILD URL**: Choose `sol=1000` or `earth_date=2015-06-03`
3. **OPTIONAL**: Filter by camera (FHAZ, RHAZ, MAST, CHEMCAM, NAVCAM)
4. **FETCH** photos array
5. **EXTRACT** each: `img_src`, `earth_date`, `camera.full_name`, `rover.name`
6. **OUTPUT**: Photo gallery with metadata

## 🍽️ The Result
```
🔴 MARS ROVER PHOTO GALLERY
━━━━━━━━━━━━━━━━━━━━━━━━━━━
Rover: Curiosity | Sol: 1000 | Earth Date: 2015-05-30
Camera: Mast Camera (MASTCAM)

[Photo 1] https://mars.nasa.gov/msl-raw-images/...
[Photo 2] https://mars.nasa.gov/msl-raw-images/...
[Photo 3] https://mars.nasa.gov/msl-raw-images/...

Total Photos: 234
```

## 🔑 Getting Your Key
1. Go to api.nasa.gov
2. Fill in name and email
3. Key is emailed instantly (or use DEMO_KEY for testing)
