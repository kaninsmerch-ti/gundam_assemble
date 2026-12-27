---
name: thai-voiceover-director-qa
description: >-
  Thai short-form voiceover direction and 3-layer automated audio QA for
  Gundam Assemble Reels/Shorts using NECTEC Thai prosody rules (8–12 syllable
  breath lines, 2-tier micro/reveal pauses), PaxaLabs TTS ([short pause]/[style])
  & Gemini 3.8 Flash TTS (speech_metadata.style per-sentence emotion arcs +
  <short pause>/<long pause> tags), FFmpeg pacing/silence checks, and Gemini
  Multimodal Audio Judge QA.
  Use whenever writing, reviewing, directing, or auditing Thai TTS narration
  before video assembly.
---

# Thai Voiceover Director & 3-Layer Audio QA

Transforms raw Thai Reel scripts (`vo_thai`) into natural, expressive, non-robotic narration (`vo_segments`) and runs a deterministic + multimodal Audio QA pass **before** burning captions or rendering MP4s.

---

## Part 1 — Thai Voiceover Director Rules (Pre-Synthesis)

### 1. NECTEC `8–12` Syllable Breath-Line Rule
- Thai is written without spaces between words; natural Thai speech pauses roughly every **`8–12` syllables** (hard ceiling: **`14` syllables** per breath group).
- **Forbidden Breaks:** Never insert pauses inside compound words, noun-modifier pairs, proper unit names, or between a **number and its unit** (never split `7 / VP`, `ลบ / อัปเกรด`, `กันดั้ม / วิดาร์`, `Timeline / 0`).

### 2. Two-Tier Pause Hierarchy
| Tier | Symbol / Tag | Duration | Where to Place |
| :--- | :--- | :---: | :--- |
| **Micro Pause (`/`)** | `,` or `<short pause>` | `~0.15–0.25 s` | Before Thai conjunctions (`แต่`, `ส่วน`, `แถม`, `และ`, `ถ้า`) and between dense stat items |
| **Major / Reveal Pause (`//`)** | `<long pause>`, `...`, or new `vo_segments` item | `~0.35–0.55 s` | Topic shifts (`Stats → Weapons`, `Abilities → Combo`) and right before payoff words (`S-Tier`, `Checkmate`, `Zeong`) |

### 3. Dynamic Contrast Arc (`vo_segments` — Anti-Metronome Rule)
Never use one flat `style` across an entire 45–75s Reel. Break each scene into **`vo_segments`** with distinct `speech_metadata.style` instructions (`[Emotion], [Pacing], [Pitch/Prosody]`):
- **Hook (`S01`):** `calm, slightly surprised ...` → `curious and intrigued, rising inflection`
- **Stats / Rules (`S02`, `S03` setup):** `calm and informative, moderate steady pace, clear enunciation`
- **Combo / Climax (`S03` combo, `S04`, `S06` verdict):** `excited, punchy gamer tone` / `bold climax emphasis`
- **Warning (`S03` caveat):** `firm, serious warning tone, speaking slowly` (down-toning)
- **Closing CTA (`S06`):** `warm, casual, friendly closing tone, unhurried`

**Statistical Showdown Mode (`28–38s`, 5-Act Escalation Arc):**
- **`S01` Binary VS Hook:** `curious, sharp Thai gamer hook, punchy rising inflection` (zero preamble)
- **`S02` 1-Rule Combo Setup:** `crisp, upbeat tactical explainer, clean steady pace`
- **`S03` Rule-of-Three Base Escalation (`0% / 0% / 11%`):** `brisk countdown tone` → brief `<short pause>` → `punchy reveal + plain-language math` (**avoid** raw jargon like `CV`, `ED/TL`, `SD` in Short VO!)
- **`S04` Boosters & KO Climax (`75.2%`):** `building excitement` → `<short pause>` → `bold climax emphasis on 0 HP / 75.2% & shield robustness`
- **`S05` Reality Check & Request Loop CTA:** `calm, honest, realistic takeaway` → `warm, inviting comment-loop question` (always say `"ตอนหน้า"`, never hardcode episode numbers)

### 4. Inline Tag & Verbatim Hygiene (PaxaLabs Primary & Gemini Fallback)
- **PaxaLabs (`paxa-tts-flash-v2`, primary via `scripts/prepare_episode_tts.py`):** Uses square-bracket tags (`[short pause]`, `[pause]`, `[long pause]`, `[laughs]`, `[sighs]`, and `[style description]`) plus XML spans (`<emph>...</emph>`, `<whisper>...</whisper>`). `prepare_episode_tts.py` automatically converts existing Gemini `<short pause>`/`<long pause>`/`<laugh>`/`<sigh>` tags to Paxa `[...]` tags and retries cleanly if `400 tag_invalid` occurs.
- **Gemini 3.8 TTS (fallback):** Reads input text **strictly verbatim** — NEVER put stage directions like `(พูดตื่นเต้น)` in text. Allowed inline tags (`<...>`): `<short pause>`, `<long pause>`, `<breath>`, `<sigh>`, `<laugh>`, `<cough>` (never non-vocal SFX tags).
- Clean symbols before synthesis: replace `→` with `, `, `+2`/`+1` with `บวก 2`/`บวก 1`, and `—` with `, `.
- **Lexical-Tone Preservation:** Keep playback at true **`1.00×`** (max `1.05×` only if total Reel runtime approaches `90s`; never `> 1.10×` on dense Thai stats, which flattens Thai tones).

### 5. Locked Gundam Assemble Pronunciation Reference (Enforce on Every Audit)
Always verify ASR back-transcription matches these approved Thai hobbyist pronunciations:
- **`Zaku` / `Char's Zaku II`** → **`ซากุ`** / **`ซากุทูของชาร์`** *(never `"แซ็ค"`)*
- **`RX-78-2`** → **`อาร์เอ็กซ์ เจ็ดสิบแปด ขีด สอง`** *(never `"เจ็ดแปด"`)*
- **`%`** → Write **`เปอร์เซ็นต์`** explicitly inside `vo_segments` so Thai TTS never skips or misreads `%`
- **Core Game Terms:** `Fracture` = `แฟร็กเจอร์` · `Timeline` = `ไทม์ไลน์` · `D10` = `เต๋าดีสิบ` · `HP` = `เอชพี` · `One-Shot` = `วันช็อต` · `Epic Shot` = `อีปิกช็อต` · `AOE` = `เอโออี` · Closing CTA always says **`"ตอนหน้า"`** (never hardcode episode numbers).

---

## Part 2 — 3-Layer Automated Audio QA (`scripts/audit_thai_tts.py`)

Run immediately after synthesizing and trimming scene WAVs:

```powershell
python ".agents/skills/thai-voiceover-director-qa/scripts/audit_thai_tts.py" --storyline "canva/Gundam Assemble/<EP>/<ep>-storyline.json" --audio-dir "assets/audio/<ep>_scenes/trimmed"
```

### What Each Layer Checks
1. **Layer 1 — FFmpeg Acoustic & Pacing Metrics (`$0`):**
   - **Speaking Rate (`chars/sec`):** Spoken characters (excluding whitespace and `<...>`) divided by duration. Warns if rushed (`> 14.5 chars/s` on dense stats).
   - **Silence / Pause Check (`silencedetect=noise=-32dB:d=0.10`):** Verifies intentional pauses exist and no dead air exceeds `0.90s`.
   - **Loudness / Clipping (`volumedetect`):** `mean_volume` within `[-22, -10] dB` and `max_volume < -0.3 dB`.
2. **Layer 2 — ASR Back-Transcription & Entity Check (`gemini-2.5-flash` Audio Judge):**
   - Transcribes what was actually heard and checks that key English/Thai Gundam entities (`Char's Zaku II`, `7 VP`, `Checkmate`, `Fracture`, `Zeong`, etc.) survived cleanly.
3. **Layer 3 — Audio LLM-as-a-Judge (`1–5` Rubric):**
   - Scores 5 axes: `pacing_clarity`, `pause_naturalness`, `emotion_contrast`, `thai_eng_pronunciation`, `non_robotic_flow`.
   - **Pass Gate:** Every scene must score **`>= 4`** on all 5 axes and return `verdict: "PASS"`. If any scene returns `RE-ROLL`, apply its `fix_suggestion` to `vo_segments`, re-synthesize ONLY that scene (`--scene sXX`), and re-run `audit_thai_tts.py --scene sXX`.
