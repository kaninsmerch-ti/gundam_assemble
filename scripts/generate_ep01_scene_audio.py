import asyncio
from pathlib import Path
import edge_tts

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "audio" / "ep01_scenes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "th-TH-NiwatNeural"
RATE = "+6%"

SCENES = [
    (
        "ep01-s01",
        "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย",
    ),
    (
        "ep01-s02",
        "จนผมไปลองจัดกล่องนี้มา กันดั้ม แอสเซมเบิล บอร์ดเกมกันพลาตัวจิ๋วห้าเซนจากบันได",
    ),
    (
        "ep01-s03",
        "เอาจริงตอนแรกก็แอบลังเลนะ หุ่นมันจิ๋วแค่ห้าเซน ฉากในกล่องก็เป็นกระดาษ แถมเปิดมาเป็นพลาสติกสีเทา ต้องมาตัดเส้นหรือทำสีเอง",
    ),
    (
        "ep01-s04",
        "แต่พอได้ลองตั้งกระดานเล่นกับเพื่อนจริงๆ เออ มันส์กว่าที่คิดเยอะ!",
    ),
    (
        "ep01-s05",
        "ฟีลเหมือนเอา วอร์แฮมเมอร์ มาย่อส่วนเป็นกันดั้ม แต่เล่นง่ายกว่ามาก ไม่ต้องวัดตลับเมตร เดินตามช่องหกเหลี่ยม แล้วทอยเต๋าดีสิบสู้กันเลย แถมงบแค่พันต้นๆ กล่องเดียวได้หุ่นหกตัว เล่นได้สองคนครบ",
    ),
    (
        "ep01-s06",
        "ใครสายต่อหุ่นแต่อยากลองเอาหุ่นมาสู้กันจริงๆ ผมว่าอันนี้เริ่มง่ายสุดละ เล่นยากไหม หรือไม่ทำสีเล่นได้หรือเปล่า เมนต์ถามไว้เลย เดี๋ยวทำคลิปตอบให้ครับ",
    ),
]


async def generate_one(stem: str, text: str) -> None:
    mp3_path = OUT_DIR / f"{stem}.mp3"
    communicate = edge_tts.Communicate(text, voice=VOICE, rate=RATE)
    with open(mp3_path, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
    print(f"Generated: {mp3_path.name} ({mp3_path.stat().st_size:,} bytes)")


async def main() -> None:
    for stem, text in SCENES:
        for attempt in range(1, 3):
            try:
                await generate_one(stem, text)
                break
            except Exception as exc:
                print(f"Attempt {attempt} failed for {stem}: {exc}")
                await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(main())
