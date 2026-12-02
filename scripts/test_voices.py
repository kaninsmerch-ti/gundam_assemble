import asyncio
from pathlib import Path
import edge_tts

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "audio" / "voice-tests"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HOOK_TEXT = (
    "กันพลาตัวจิ๋วห้าเซนในกล่องเริ่มต้น สวยไม่พอ ดันใส่ตัวเมต้าระดับเอสเทียร์มาให้ถึงสองตัว "
    "ตัวแรก กันดั้มวิดาร์ เริ่มไทม์ไลน์หนึ่ง ฟันเบิร์สต์เซเบอร์ทอยเต๋าแปดลูกจุกๆ"
)

TESTS = [
    ("01-niwat-fast-plus15", "th-TH-NiwatNeural", "+15%", "+0Hz"),
    ("02-niwat-deep-minus5hz", "th-TH-NiwatNeural", "+10%", "-5Hz"),
    ("03-andrew-multilingual", "en-US-AndrewMultilingualNeural", "+10%", "+0Hz"),
    ("04-brian-multilingual", "en-US-BrianMultilingualNeural", "+10%", "+0Hz"),
    ("05-ava-multilingual", "en-US-AvaMultilingualNeural", "+10%", "+0Hz"),
    ("06-emma-multilingual", "en-US-EmmaMultilingualNeural", "+10%", "+0Hz"),
]


async def main() -> None:
    for stem, voice, rate, pitch in TESTS:
        out_path = OUT_DIR / f"{stem}.mp3"
        for attempt in range(1, 3):
            try:
                comm = edge_tts.Communicate(HOOK_TEXT, voice=voice, rate=rate, pitch=pitch)
                await comm.save(str(out_path))
                if out_path.exists() and out_path.stat().st_size > 1000:
                    print(f"OK: {out_path.name} ({out_path.stat().st_size:,} bytes)")
                    break
            except Exception as exc:
                print(f"Attempt {attempt} failed for {stem}: {exc}")
                if out_path.exists() and out_path.stat().st_size == 0:
                    out_path.unlink()
                await asyncio.sleep(2)
        await asyncio.sleep(1.5)


if __name__ == "__main__":
    asyncio.run(main())
