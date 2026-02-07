# Recipe 15: Text-to-Speech Converter

## 🎯 The Problem
Convert written text to natural-sounding audio files.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **VoiceRSS** | 350 requests/day | [voicerss.org](https://www.voicerss.org/) |

**Endpoint**: `https://api.voicerss.org/?key={KEY}&hl=en-us&src=Hello%20World`

## 📋 The Logic (Step by Step)
1. **INPUT**: Text to convert, Language, Voice style
2. **BUILD URL** with parameters:
   - `hl` - Language (en-us, hi-in, etc.)
   - `src` - Text (URL-encoded)
   - `c` - Codec (MP3, WAV, OGG)
   - `f` - Format (8khz_8bit_mono, 44khz_16bit_stereo, etc.)
3. **FETCH** - Response is audio binary
4. **SAVE** to file: `output.mp3`
5. **PLAY** using audio library

## 🍽️ The Result
An MP3 file containing natural-sounding speech of your input text.

## 🔑 Getting Your Key
1. Register at voicerss.org
2. Confirm email
3. Copy API key from account page

## 💡 Supported Languages
English, Hindi, Spanish, French, German, Chinese, Japanese, Korean, Arabic, and 50+ more.
