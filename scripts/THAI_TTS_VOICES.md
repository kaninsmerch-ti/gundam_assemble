# Thai TTS Voices Catalog & Tuning Guide

Complete reference of all **Thai-capable voices** usable with [generate_thai_tts.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/generate_thai_tts.py) (free `edge-tts`), plus external Thai TTS alternatives if you want more character voices later.

---

## 1. Free Local `edge-tts` Voices (12 Total)

### A. Native Thai Voices (2 — Authentic Thai Tones)
| Voice ID | Gender | Content Category | Personality / Style | Notes |
| :--- | :---: | :--- | :--- | :--- |
| `th-TH-NiwatNeural` | Male | General | Friendly, Positive | **Recommended default** — crisp, reliable, great at `+10%` to `+15%` speed. |
| `th-TH-PremwadeeNeural` | Female | General | Friendly, Positive | Clear female Thai voice *(Microsoft's free endpoint occasionally drops with error `1006` — retry or use a multilingual voice if unavailable)*. |

### B. Multilingual Neural Voices (10 — Speak Thai + Mixed English)
These voices can read Thai scripts and pronounce English Gundam names naturally, with a light conversational/foreign cadence depending on the base locale:

| Voice ID | Gender | Content Category | Personality / Style | Best For |
| :--- | :---: | :--- | :--- | :--- |
| `en-US-AndrewMultilingualNeural` | Male | Conversation, Copilot | Warm, Confident, Authentic, Honest | Smooth meta breakdowns & storytelling |
| `en-US-BrianMultilingualNeural` | Male | Conversation, Copilot | Approachable, Casual, Sincere | Friendly beginner guides |
| `en-AU-WilliamMultilingualNeural` | Male | General | Friendly, Positive | Upbeat product reviews |
| `en-US-AvaMultilingualNeural` | Female | Conversation, Copilot | Expressive, Caring, Pleasant, Friendly | Expressive hooks & guides |
| `en-US-EmmaMultilingualNeural` | Female | Conversation, Copilot | Cheerful, Clear, Conversational | Fast tips & affiliate CTAs |
| `fr-FR-RemyMultilingualNeural` | Male | General | Friendly, Positive | Alternative male tone |
| `fr-FR-VivienneMultilingualNeural` | Female | General | Friendly, Positive | Alternative female tone |
| `it-IT-GiuseppeMultilingualNeural` | Male | General | Friendly, Positive | Alternative male tone |
| `ko-KR-HyunsuMultilingualNeural` | Male | General | Friendly, Positive | Soft Asian-cadence male voice |
| `pt-BR-ThalitaMultilingualNeural` | Female | General | Friendly, Positive | Alternative female tone |

---

## 2. How to Adjust Speed, Pitch & Volume

### In [generate_thai_tts.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/generate_thai_tts.py)
Edit `rate` (speed) and optionally pass `pitch` or `volume` into `edge_tts.Communicate(...)`:

```python
communicate = edge_tts.Communicate(
    text,
    voice="th-TH-NiwatNeural",
    rate="+15%",    # Speed: "-20%" (slow) to "+30%" (very fast)
    pitch="-3Hz",   # Pitch: "-10Hz" (deeper) to "+10Hz" (higher)
    volume="+0%",   # Volume: "-50%" to "+50%"
)
```

### Quick Preset Guide for Reels
| Vibe | `rate` | `pitch` | Best Use |
| :--- | :---: | :---: | :--- |
| **Calm Explainer** | `+0%` | `+0Hz` | Slow rules walkthroughs |
| **Snappy Reel (Default)** | `+10%` | `+0Hz` | Standard 30–35s meta / affiliate Reels |
| **High-Energy TikTok Hook** | `+15%` to `+18%` | `+2Hz` | Fast tier lists, combo bursts, debate hooks |
| **Deep Dramatic Narrator** | `+8%` | `-5Hz` | Boss unit reveals (Zeong, Unicorn, Wing Zero) |

### Instant CLI Test Command (No Script Edit Needed)
```powershell
python -m edge_tts --voice th-TH-NiwatNeural --rate="+15%" --pitch="-3Hz" --text "กันพลาตัวจิ๋วห้าเซน สวยไม่พอ ดันโกงติดเอสเทียร์ถึงสองตัว" --write-media assets/audio/test.mp3
```

---

## 3. Phonetic Thai Pronunciation Cheat Sheet (Gundam Assemble)

Write the **Thai TTS input** using the middle column so voices pronounce every term cleanly, while keeping the **on-screen caption** in the right column:

| Term | Write in TTS Script (Audio) | Show on Screen (Caption) |
| :--- | :--- | :--- |
| `Gundam Assemble` | กันดั้ม แอสเซมเบิล | `Gundam Assemble` |
| `ST01` / `EX01` / `EX02` | เอสทีศูนย์หนึ่ง / อีเอ็กซ์ศูนย์หนึ่ง / อีเอ็กซ์ศูนย์สอง | `ST01` / `EX01` / `EX02` |
| `PA01` / `DX01` | พีเอศูนย์หนึ่ง / ดีเอ็กซ์ศูนย์หนึ่ง | `PA01` / `DX01` |
| `S-Tier` | เอสเทียร์ | `S-TIER` |
| `Gundam Vidar` | กันดั้มวิดาร์ | `Gundam Vidar` |
| `Char's Zaku II` | แซ็คทูของชาร์ *(or แซ็คชาร์)* | `Char's Zaku II` |
| `Wing Gundam Zero` | วิงกันดั้มซีโร่ | `Wing Gundam Zero` |
| `Barbatos Lupus Rex` | บาร์บาทอสลูปัสเร็กซ์ | `Barbatos Lupus Rex` |
| `Gundam Aerial` | กันดั้มแอเรียล | `Gundam Aerial` |
| `Darilbalde` | ดาริลบัลเด้ | `Darilbalde` |
| `Unicorn Gundam` | ยูนิคอร์นกันดั้ม | `Unicorn Gundam` |
| `Timeline` | ไทม์ไลน์ | `Timeline` / `TL` |
| `Fracture` | แฟร็กเจอร์ | `Fracture` |
| `Disarm` / `Slow` | ดิสอาร์ม / สโลว์ | `Disarm` / `Slow` |
| `Burst Saber` | เบิร์สต์เซเบอร์ | `Burst Saber` |
| `Heat Hawk` | ฮีตฮอว์ก | `Heat Hawk` |
| `Checkmate` | เช็คเมต | `Checkmate` |

---

## 4. External Thai TTS Platforms (If You Want Even More Voices Later)

| Platform | Thai Voice Count | Pricing | Strengths |
| :--- | :--- | :--- | :--- |
| **Botnoi Voice** (`voice.botnoi.ai`) | **100+ native Thai voices** | Free trial / credit packs | Built specifically for Thailand; gamer, excited reviewer, narrator, and casual Thai slang tones. |
| **ElevenLabs** (`elevenlabs.io`) | Dozens of Multilingual v2 / Flash v2.5 voices + cloning | Free tier (~10k chars/mo = ~10–15 Reels) | Most human-sounding emotion and natural Thai + English mixing. |
| **Microsoft Azure Speech** | **3 native Thai** (`Niwat`, `Premwadee`, **`th-TH-AcharaNeural`**) + Multilingual | Free tier (500k chars/mo) | Adds `AcharaNeural` (female) with official API stability (no `1006` drops). |
| **Google Cloud TTS / Gemini TTS** | `th-TH-Standard-A`, `th-TH-Neural2-C`, Gemini Chirp/Multilingual | Free monthly quota | Very clean Thai intonation and reliable API. |
| **TikTok Native TTS** | Built-in Thai TikTok voices | Free inside TikTok app | Zero setup, familiar TikTok feel — though tied to TikTok upload workflow. |
