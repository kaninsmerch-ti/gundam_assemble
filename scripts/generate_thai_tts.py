import asyncio
from pathlib import Path
import edge_tts

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "audio"
OUT_DIR.mkdir(parents=True, exist_ok=True)

BASE_SCRIPT = (
    "กันพลาตัวจิ๋วห้าเซนในกล่องเริ่มต้น สวยไม่พอ ดันใส่ตัวเมต้าระดับเอสเทียร์มาให้ถึงสองตัว! "
    "ตัวแรก กันดั้มวิดาร์ เริ่มไทม์ไลน์หนึ่ง ขยับไวมาก ยิงปืนพกเบิ้ลฟรีที่ไทม์ไลน์ศูนย์ "
    "แถมฟันเบิร์สต์เซเบอร์ทอยเต๋าแปดลูกจุกๆ ไม่ต้องเสียเทิร์นชาร์จ! "
    "แต่ตัวที่สองโหดกว่า แซ็คทูของชาร์ แดชไกลขึ้นอีกหนึ่งช่อง ใช้เช็คเมตลบอัปเกรดศัตรูทิ้ง "
    "แล้วฟันฮีตฮอว์กแค่ไทม์ไลน์สอง แปะแฟร็กเจอร์รอวิดาร์มาปิดเกมในเทิร์นเดียว! "
    "วิดาร์หรือแซ็คชาร์ คุณเลือกปั้นตัวไหนก่อน คอมเมนต์มาคุยกัน "
    "ส่วนกล่องเอสทีศูนย์หนึ่งกับซองด้าน ปักตะกร้าไว้ให้ด้านล่างแล้ว"
)

SAMPLES = [
    ("reel01-sample-niwat-male", "th-TH-NiwatNeural", BASE_SCRIPT + "ครับ!", "+10%"),
    ("reel01-sample-premwadee-female", "th-TH-PremwadeeNeural", BASE_SCRIPT + "ค่ะ!", "+10%"),
]


async def generate_one(stem: str, voice: str, text: str, rate: str) -> None:
    mp3_path = OUT_DIR / f"{stem}.mp3"
    srt_path = OUT_DIR / f"{stem}.srt"
    communicate = edge_tts.Communicate(text, voice=voice, rate=rate)
    submaker = edge_tts.SubMaker()

    with open(mp3_path, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)

    srt_path.write_text(submaker.get_srt(), encoding="utf-8")
    print(f"Generated: {mp3_path.name} ({mp3_path.stat().st_size:,} bytes) + {srt_path.name}")


async def main() -> None:
    for stem, voice, text, rate in SAMPLES:
        mp3_path = OUT_DIR / f"{stem}.mp3"
        if mp3_path.exists() and mp3_path.stat().st_size > 10000:
            print(f"Skipping existing: {mp3_path.name}")
            continue
        for attempt in range(1, 4):
            try:
                await generate_one(stem, voice, text, rate)
                break
            except Exception as exc:
                print(f"Attempt {attempt} failed for {stem}: {exc}")
                await asyncio.sleep(3)
        await asyncio.sleep(2)


if __name__ == "__main__":
    asyncio.run(main())
