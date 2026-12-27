# Thai TTS Voices Catalog & Tuning Guide

Complete reference for **PaxaLabs TTS (`paxa-tts-flash-v2` — Primary Studio Engine)**, **Gemini 3.8 Flash TTS** (Secondary Studio Engine — used in **EP 02 V4–EP 06**), and **free local `edge-tts`** ([generate_thai_tts.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/generate_thai_tts.py)), plus external Thai TTS alternatives.

---

## 1. PaxaLabs TTS (`paxa-tts-flash-v2` — Primary Studio Engine)

Used in [prepare_episode_tts.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/prepare_episode_tts.py) and [test_paxa_tts.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/test_paxa_tts.py). Docs: https://paxalabs.com/th/docs. Native `24 kHz` WAV (`POST https://api.paxalabs.com/v1/tts`), handles Thai + English + Mandarin code-switching cleanly inside the same sentence, and reads `PAXA_API_KEY` (`pxa_...`) from environment or `.env` in either `Gundam Assemble` or `Affiliate Deals`.

### A. Recommended Studio Voices (`paxa-tts-flash-v2`)
| Voice ID | Gender | Character / Vibe | Best For |
| :--- | :---: | :--- | :--- |
| **`kluaytod`** *(Locked Default — Gundam)* | Male | Goofy, good-natured playful sidekick | Fun, lively Gunpla/tabletop reviews & hooks |
| **`khaijiao`** | Male | High-energy esports / game commentator | Action combos, tier verdicts, hype highlights |
| **`massaman`** | Male | Deep, cinematic leading man | Trailers, boss reveals (Zeong, Epyon, Wing Zero) |
| **`mooping`** | Male | Energetic, street-style delivery | Casual peer-to-peer tips & hot takes |
| **`khanomkrok`** | Male | Calm, warm elder / lead narrator | Documentary lore & deep rules breakdowns |
| **`khanomchan`** *(Locked Default — Affiliate)* | Female | Sunny, lively chat voice for social clips | Product reviews, upbeat Reels |
| **`nomyen`** | Female | Bright, natural bilingual lead | Alternative product review / lifestyle reads |
| **`foithong`** | Female | Steady storyteller / narrator | Longer reads, expressive emotion tags |

> List all 50+ live voices: `python scripts/test_paxa_tts.py --list-voices` (or `--gender m` / `--gender f`).

### B. PaxaLabs Inline Tags (`[...]`) & Auto-Conversion
`paxa-tts-flash-v2` uses square-bracket tags instead of Gemini's `<...>` tags (`prepare_episode_tts.py` converts Gemini tags automatically and retries without brackets if `400 tag_invalid` occurs):
- **Direction/Style:** `[excited, punchy gamer tone]`, `[โฆษณาสินค้า น้ำเสียงกระฉับกระเฉง]`
- **Pauses:** `[short pause]`, `[pause]`, `[long pause]`, or `[pause 300ms]` (max `500ms`)
- **Sounds:** `[laughs]`, `[sighs]`, `[um]`, `[hmm]`, `[เอ่อ]`
- **XML spans:** `<emph>word</emph>`, `<whisper>text</whisper>`

### C. Quick Commands
```powershell
python "scripts/test_paxa_tts.py" --check
python "scripts/test_paxa_tts.py" --list-voices --gender m
python "scripts/test_paxa_tts.py" --voices kluaytod khaijiao massaman mooping
python "scripts/prepare_episode_tts.py" --storyline "canva/Gundam Assemble/EP07/ep07-storyline.json"
```

---

## 2. Gemini 3.8 Flash TTS (`gemini-3.8-flash-tts` — Secondary Studio Engine)

Used in [prepare_ep02_v4_fenrir_audio.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/prepare_ep02_v4_fenrir_audio.py) and [test_gemini_tts.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/test_gemini_tts.py). Outputs native `24 kHz` WAV (`audio/wav`) and handles mixed Thai + English Gundam names naturally.

### A. Chosen & Recommended Studio Voices
| Voice ID | Character / Vibe | Best For | Audition File |
| :--- | :--- | :--- | :--- |
| **`Fenrir`** *(Chosen Default)* | Excitable, punchy gamer energy | Action combos, tier verdicts, enthusiast hooks | `assets/audio/gemini_tts_tests/02-fenrir-excitable-mixed.wav` |
| **`Puck`** | Upbeat, friendly, conversational | Casual peer-to-peer storytelling & beginner tips | `assets/audio/gemini_tts_tests/01-puck-upbeat-mixed.wav` |
| **`Charon`** | Informative, clear, grounded | Rules explainers & structured unit breakdowns | `assets/audio/gemini_tts_tests/03-charon-informative-mixed.wav` |

### B. `vo_thai` vs. `vo_phonetic` Rule
- **Gemini 3.8 Flash TTS (`Fenrir`) reads `vo_thai` (mixed Thai + English):** e.g., `Char's Zaku II`, `Gundam Assemble`, `ST01`, `Checkmate`, `Fracture`, `Timeline 0`, `S-Tier`.
- **`edge-tts` (`th-TH-NiwatNeural`) reads `vo_phonetic` (Thai-only phonetics):** e.g., `แซ็คทูของชาร์`, `เอสทีศูนย์หนึ่ง`, `เช็คเมต`.
- If Gemini mispronounces one specific English term during review, replace *only that term* with Thai phonetics inside `vo_thai`.

### C. Verbatim Transcript Rule & Inline Pause / Vocal Tags (`<...>`)
Gemini 3.8 TTS reads input text **strictly verbatim** — **never** write stage directions like `(พูดตื่นเต้น)` or `[เน้นเสียง]` inside plain text, or it will read them aloud. Separate **point-in-time pauses/vocalizations** (`<...>`) from **turn-level tone/emotion** (`speech_metadata.style`):

| Control Type | Syntax in `vo_thai` | Approx. Pause / Effect |
| :--- | :--- | :--- |
| Space (` `) | `"เลือด 12"` | `~0.05–0.10 s` (minimal break) |
| Comma (`,`) | `"เลือด 12, แค่ 7 VP, เริ่ม Timeline 2"` | `~0.15–0.22 s` (short list separator) |
| Ellipsis / Period (`...` / `.`) | `"บางสุดในกล่อง ST01..."` | `~0.30–0.45 s` (clear breath pause) |
| Newline (`\n`) | `"จบ 3 สกิล\nพอเล่นจริง..."` | `~0.45–0.65 s` (topic shift) |
| Inline Pause Tag | `<short pause>` / `<long pause>` | Explicit controlled pause without changing text |
| Inline Vocal Tag | `<breath>`, `<sigh>`, `<laugh>`, `<cough>` | Point-in-time human vocalization *(never use SFX tags like `<clap>`)* |

- **Avoid in `vo_thai`:** `→` (write `,` or `แล้ว`), `+2`/`+1` (write `บวก 2`/`บวก 1`), and `:` before long clauses (prefer `...`).

### D. Free-Form `speech_metadata.style` Cheat Sheet (Per-Scene or Per-Sentence)
`style` accepts **free-form English instructions**. Combine with the formula **`[Emotion], [Pacing], [Pitch/Prosody]`**:

| Category | Proven `style` Phrases |
| :--- | :--- |
| **Emotion / Vibe** | `curious and intrigued` · `slightly surprised` · `calm and informative` · `excited and enthusiastic` · `hyped, punchy gamer tone` · `firm, serious warning tone` · `confident and bold` · `playful and teasing` · `whispering` · `warm, casual, friendly closing tone` |
| **Pacing** | `speaking slowly` · `moderate, steady pace` · `unhurried, clear enunciation` · `speaking rapidly` · `fast-paced` |
| **Pitch / Prosody** | `high pitch, cheerful and excited inflection` · `low pitch, dramatic and bold` · `rising inflection` · `bold climax emphasis` · `monotone and flat` |

To **shift emotion mid-scene** in a single seamless turn, split the scene into multiple `content` items (`vo_segments`), each with its own `speech_metadata.style`:
```json
{
  "id": "S03",
  "vo_segments": [
    {
      "style": "calm and informative, moderate steady pace, clear enunciation",
      "text": "มาดู 3 สกิลก่อนเข้าคอมโบครับ <short pause> Checkmate จ่าย 1 Energy แม่น บวก 2 แถมลบอัปเกรด"
    },
    {
      "style": "excited, punchy gamer tone",
      "text": "<short pause> พอเล่นจริงให้อ้อมข้างครับ กด Checkmate, ยิง Bazooka เอาฟรี Dash, แล้วพุ่งเตะชิ่งหนีเลย!"
    },
    {
      "style": "firm, serious warning tone, speaking slowly",
      "text": "<short pause> ห้ามเอาไปชนตรงๆ นะครับ!"
    }
  ]
}
```

### E. Post-TTS Speed (`--tempo`) & Scene Gap Tuning (0 API Calls)
- **Pitch-preserved speed adjustment** in `prepare_ep02_v4_fenrir_audio.py`:
  ```powershell
  python "c:\Time\Project\Gundam Assemble\scripts\prepare_ep02_v4_fenrir_audio.py" --trim-only --tempo 1.00
  ```
  - `1.00` = natural Fenrir speed (best when script already uses `<short pause>` + concise phrasing)
  - `1.12` = slightly brisk (`EP 02 V4` current draft)
  - `1.24` = rapid Reels cadence
- **Inter-scene breathing room** in `<ep>-manifest.json`: set `"gap_between": 0.14` (snappy) up to `0.30–0.35` (relaxed pauses between scenes).

---

## 2. Free Local `edge-tts` Voices (12 Total)

### A. Native Thai Voices (2 — Authentic Thai Tones)
| Voice ID | Gender | Content Category | Personality / Style | Notes |
| :--- | :---: | :--- | :--- | :--- |
| `th-TH-NiwatNeural` | Male | General | Friendly, Positive | **Recommended `edge-tts` default** — crisp, reliable, great at `+8%` to `+15%` speed. |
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

## 3. How to Adjust `edge-tts` Speed, Pitch & Volume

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

## 4. Phonetic Thai Pronunciation Cheat Sheet (For `vo_phonetic` / `edge-tts`)

Write the **Thai TTS input** using the middle column for `edge-tts` (`vo_phonetic`), while keeping the **on-screen caption** (`vo_thai` / `.srt` / `.ass`) in the right column:

| Term | Write in `vo_phonetic` (`edge-tts`) | Show on Screen / `vo_thai` |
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

## 5. External Thai TTS Platforms (If You Want Even More Voices Later)

| Platform | Thai Voice Count | Pricing | Strengths |
| :--- | :--- | :--- | :--- |
| **Botnoi Voice** (`voice.botnoi.ai`) | **100+ native Thai voices** | Free trial / credit packs | Built specifically for Thailand; gamer, excited reviewer, narrator, and casual Thai slang tones. |
| **ElevenLabs** (`elevenlabs.io`) | Dozens of Multilingual v2 / Flash v2.5 voices + cloning | Free tier (~10k chars/mo = ~10–15 Reels) | Most human-sounding emotion and natural Thai + English mixing. |
| **Microsoft Azure Speech** | **3 native Thai** (`Niwat`, `Premwadee`, **`th-TH-AcharaNeural`**) + Multilingual | Free tier (500k chars/mo) | Adds `AcharaNeural` (female) with official API stability (no `1006` drops). |
| **Google Cloud TTS / Gemini TTS** | `th-TH-Standard-A`, `th-TH-Neural2-C`, Gemini 3.8 TTS | Free monthly quota | Very clean Thai intonation, per-sentence `style` control, and `<short pause>` tags. |
| **TikTok Native TTS** | Built-in Thai TikTok voices | Free inside TikTok app | Zero setup, familiar TikTok feel — though tied to TikTok upload workflow. |
