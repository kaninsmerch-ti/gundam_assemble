import asyncio
from pathlib import Path
import edge_tts

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "audio"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Option A: Authentic Thai "เพื่อนป้ายยาแบบจริงใจ" (natural peer-to-peer tone, zero hard-sell)
OPTION_A_SCRIPT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนผมไปลองจัดกล่องนี้มา กันดั้ม แอสเซมเบิล "
    "เอาจริงตอนแรกก็แอบลังเลนะ หุ่นมันจิ๋วแค่ห้าเซน "
    "ฉากในกล่องก็เป็นกระดาษ แถมเปิดมาเป็นพลาสติกสีเทา ต้องมาตัดเส้นหรือทำสีเอง "
    "แต่พอได้ลองตั้งกระดานเล่นกับเพื่อนจริงๆ เออ มันส์กว่าที่คิดเยอะ! "
    "ฟีลเหมือนเอา วอร์แฮมเมอร์ มาย่อส่วนเป็นกันดั้ม แต่เล่นง่ายกว่ามาก "
    "ไม่ต้องวัดตลับเมตร เดินตามช่องหกเหลี่ยม แล้วทอยเต๋าสู้กันเลย "
    "แถมงบแค่พันต้นๆ กล่องเดียวได้หุ่นหกตัว เล่นได้สองคนครบ "
    "ใครสายต่อหุ่นแต่อยากลองเอาหุ่นมาสู้กันจริงๆ ผมว่าอันนี้เริ่มง่ายสุดละ "
    "อยากรู้ไหมว่ามันเล่นยากแค่ไหน หรือไม่ทำสีเล่นได้ไหม เมนต์ถามไว้เลย เดี๋ยวทำคลิปตอบให้ครับ"
)

SAMPLES = [
    ("beg-ep01-optionA-niwat", "th-TH-NiwatNeural", OPTION_A_SCRIPT, "+6%"),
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
        for attempt in range(1, 4):
            try:
                await generate_one(stem, voice, text, rate)
                break
            except Exception as exc:
                print(f"Attempt {attempt} failed for {stem}: {exc}")
                await asyncio.sleep(2)


if __name__ == "__main__":
    asyncio.run(main())
