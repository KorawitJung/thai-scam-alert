# เรดาร์มิจฉาชีพ (Scam Radar TH)

เว็บติดตามกลโกงออนไลน์ที่กำลังระบาดในไทย อัปเดตเองทุกเช้า พร้อมคำเตือนที่แชร์ได้ และสคริปต์คลิปสั้นสำหรับ TikTok / IG
ข้อความที่ AI เขียนจะขึ้นเว็บก็ต่อเมื่อเจ้าของกดอนุมัติแล้วเท่านั้น

## ทำงานอย่างไร

```
06:30 ทุกวัน (GitHub Actions, ฟรี ไม่ต้องมีเซิร์ฟเวอร์)
  src/build.py
    ├─ Google News RSS: ค้นข่าว 10 ประเภทกลโกง + คำค้นรวม "มิจฉาชีพ"   (src/sources.py)
    ├─ Google Trends RSS (TH): คำค้นยอดนิยมที่เกี่ยวกับกลโกง
    ├─ จัดประเภทจากคำในหัวข่าว ตัดข่าวการเมืองไทยทิ้ง                     (src/classify.py, src/scamtypes.py)
    ├─ data/items.json   คลังหัวข่าว 120 วัน (commit กลับเข้า repo)
    ├─ drafts/brief.md   สรุปว่ากลโกงไหนมาแรง ให้ routine เขียนร่าง
    └─ site/data/dashboard.json → deploy GitHub Pages
```

| ไฟล์ | หน้าที่ |
|---|---|
| `src/scamtypes.py` | ประเภทกลโกง คำค้น คำที่ใช้จัดประเภท และคำแนะนำ TH/EN ที่โชว์บนเว็บ |
| `content/warnings/*.md` | คำเตือนที่แชร์ได้ ขึ้นเว็บเฉพาะ `status: approved` |
| `content/videos/*.md` | สคริปต์คลิป 30 วินาที (ไม่ขึ้นเว็บ ใช้ทำคลิป) |
| `ROUTINE.md` | prompt สำหรับ Claude routine ที่เขียนร่างทุกวันจาก `drafts/brief.md` |
| `site/` | หน้าเว็บ (HTML/CSS/JS ล้วน ไม่มี build step) |

## การอนุมัติก่อนเผยแพร่

1. ร่างใหม่เข้ามาที่ `content/warnings/` และ `content/videos/` ด้วย `status: draft` (ยังไม่ขึ้นเว็บ)
2. อ่านร่างบน GitHub แก้ได้ตรงนั้นเลย
3. อนุมัติ: แท็บ **Actions → Approve a draft → Run workflow** ใส่ชื่อไฟล์ เช่น `2026-12-09-shopping` (ทำในแอป GitHub บนมือถือได้)
   หรือแก้บรรทัด `status: draft` เป็น `status: approved` เอง
4. ไม่เอา: ลบไฟล์ทิ้ง

## ข้อมูลจริงเท่านั้น

ถ้า Google News หรือ Google Trends ล่ม build จะหยุดและไม่เขียนอะไรเลย เว็บจะโชว์ข้อมูลของวันก่อนหน้าต่อ
`python src/build.py --fixtures` ใช้หัวข่าวสมมติใน `tests/fixtures/` เพื่อดูหน้าเว็บบนเครื่อง ไฟล์นั้นถูกติดป้าย `"source": "fixture"` และ `src/check_live.py` จะไม่ยอม deploy

## ข้อจำกัดที่ควรรู้

- ตัวเลขคือ **จำนวนข่าว** ไม่ใช่จำนวนคดี ข่าวเดียวกันจากหลายสำนักนับหลายครั้ง
- Google News ค้นย้อนหลัง 7 วันต่อรอบ ได้สูงสุด 100 ข่าวต่อคำค้น ประเภทที่ข่าวเยอะมากอาจนับขาด
- จัดประเภทด้วยคำในหัวข่าว อาจผิดได้ ปรับคำได้ที่ `src/scamtypes.py` แล้วเพิ่มเคสใน `tests/test_pipeline.py`

## รันบนเครื่อง

```bash
pip install pytest
pytest -q tests
python src/build.py --fixtures
cd site && python -m http.server 8000   # เปิด http://localhost:8000
```
