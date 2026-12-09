"""Generate 8 EP 01 V2 Thai voice audition samples using S01+S02 script."""

from __future__ import annotations

import asyncio
from pathlib import Path
import edge_tts

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "audio" / "ep01_v2_voice_tests"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THAI_MALE_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนผมไปลองจัดกล่องนี้มาครับ กันดั้ม แอสเซมเบิล บอร์ดเกมกันพลาตัวจิ๋วจากบันได "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

THAI_FEMALE_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนเราไปลองจัดกล่องนี้มาค่ะ กันดั้ม แอสเซมเบิล บอร์ดเกมกันพลาตัวจิ๋วจากบันได "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

MIXED_MALE_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนผมไปลองจัดกล่องนี้มาครับ Gundam Assemble บอร์ดเกมกันพลาตัวจิ๋วจาก Bandai "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

MIXED_FEMALE_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนเราไปลองจัดกล่องนี้มาค่ะ Gundam Assemble บอร์ดเกมกันพลาตัวจิ๋วจาก Bandai "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

TESTS = [
    ("01-niwat-plus12-snappy.mp3", "th-TH-NiwatNeural", "+12%", "+0Hz", THAI_MALE_TEXT),
    ("02-niwat-plus10-deep.mp3", "th-TH-NiwatNeural", "+10%", "-3Hz", THAI_MALE_TEXT),
    ("03-niwat-plus10-bright.mp3", "th-TH-NiwatNeural", "+10%", "+2Hz", THAI_MALE_TEXT),
    ("04-premwadee-thai-female.mp3", "th-TH-PremwadeeNeural", "+8%", "+0Hz", THAI_FEMALE_TEXT),
    ("05-andrew-multilingual-male.mp3", "en-US-AndrewMultilingualNeural", "+6%", "+0Hz", MIXED_MALE_TEXT),
    ("06-brian-multilingual-male.mp3", "en-US-BrianMultilingualNeural", "+6%", "+0Hz", MIXED_MALE_TEXT),
    ("07-hyunsu-multilingual-male.mp3", "ko-KR-HyunsuMultilingualNeural", "+6%", "+0Hz", MIXED_MALE_TEXT),
    ("08-ava-multilingual-female.mp3", "en-US-AvaMultilingualNeural", "+6%", "+0Hz", MIXED_FEMALE_TEXT),
]


async def generate_one(filename: str, voice: str, rate: str, pitch: str, text: str) -> None:
    out_path = OUT_DIR / filename
    for attempt in range(1, 4):
        try:
            comm = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch)
            with open(out_path, "wb") as f:
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        f.write(chunk["data"])
            print(f"OK   {filename} ({out_path.stat().st_size:,} bytes) [{voice} {rate} {pitch}]")
            return
        except Exception as exc:
            print(f"WARN {filename} attempt {attempt} failed: {exc}")
            if attempt < 3:
                await asyncio.sleep(1.5)
    print(f"FAIL {filename} after 3 attempts (skipped)")


async def main() -> None:
    for fname, voice, rate, pitch, text in TESTS:
        await generate_one(fname, voice, rate, pitch, text)


if __name__ == "__main__":
    asyncio.run(main())
