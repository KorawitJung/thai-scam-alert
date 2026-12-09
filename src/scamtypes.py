"""The scam types the tracker sorts news into.

Each type has
  keywords  matched against a headline to classify it. Thai words match anywhere;
            English words match whole words only, so "ai" does not match "thai".
  query     the Google News search that collects headlines for it
  th / en   label, the warning signs, and what to do; shown on the site

The advice text was written by Claude and must be reviewed by the owner like any
other published text. Change it here, not in the web app.
"""

# Words that make a headline about scams at all. A headline must contain one of
# these or a type keyword, otherwise it is dropped.
SCAM_WORDS = [
    "มิจฉาชีพ", "มิจฉา", "หลอกลวง", "หลอก", "ต้มตุ๋น", "ฉ้อโกง", "สแกม",
    "scam", "scammer", "fraud", "ดูดเงิน", "บัญชีม้า", "เตือนภัย",
]

# Headlines with these words are Thai politics. The owner does not publish Thai
# politics, so they are dropped even when they mention fraud.
POLITICS_WORDS = [
    "ปปช", "ป.ป.ช", "พรรค", "ส.ส.", "สส.", "ส.ว.", "สว.", "เลือกตั้ง", "ฝ่ายค้าน",
    "ทุจริต", "คอร์รัปชัน", "คอรัปชั่น", "นักการเมือง", "อภิปราย", "ยุบสภา", "สินบน",
]

TYPES = [
    {
        "id": "callcenter",
        "query": '"แก๊งคอลเซ็นเตอร์" OR "อ้างเป็นตำรวจ" OR "อ้างเป็นเจ้าหน้าที่"',
        "keywords": ["คอลเซ็นเตอร์", "call center", "อ้างเป็นตำรวจ", "อ้างตำรวจ", "อ้างเป็นเจ้าหน้าที่",
                     "อ้างเจ้าหน้าที่", "พัสดุผิดกฎหมาย", "อ้างสรรพากร", "อ้างดีเอสไอ", "อ้าง dsi",
                     "อ้างการไฟฟ้า", "อ้างไปรษณีย์"],
        "th": {
            "label": "แก๊งคอลเซ็นเตอร์ / อ้างเป็นเจ้าหน้าที่",
            "flags": ["โทรมาอ้างเป็นตำรวจ ธนาคาร สรรพากร หรือไปรษณีย์", "บอกว่าคุณพัวพันคดีหรือพัสดุผิดกฎหมาย",
                      "เร่งให้โอนเงินไป \"ตรวจสอบ\" หรือห้ามบอกใคร"],
            "do": ["วางสาย แล้วโทรกลับเบอร์ทางการของหน่วยงานเอง", "เจ้าหน้าที่จริงไม่ให้โอนเงินเพื่อตรวจสอบ",
                   "ถ้าโอนไปแล้ว โทร 1441 ทันทีเพื่อขอระงับบัญชี"],
        },
        "en": {
            "label": "Call-centre gangs / fake officials",
            "flags": ["A caller says they are police, a bank, the Revenue Department or the post office",
                      "They say you are linked to a crime or an illegal parcel",
                      "They rush you to transfer money \"for checking\" and tell you to keep it secret"],
            "do": ["Hang up and call the agency back on its official number",
                   "Real officials never ask you to transfer money to be checked",
                   "If you already paid, call 1441 at once to ask for the account to be suspended"],
        },
    },
    {
        "id": "investment",
        "query": '"หลอกลงทุน" OR "แชร์ลูกโซ่" OR "ลงทุนคริปโต หลอก"',
        "keywords": ["หลอกลงทุน", "ลงทุนออนไลน์", "แชร์ลูกโซ่", "ผลตอบแทนสูง", "คริปโต", "crypto",
                     "เทรด", "หุ้นปลอม", "ปันผล", "forex", "ฟอเร็กซ์"],
        "th": {
            "label": "หลอกลงทุน / แชร์ลูกโซ่",
            "flags": ["สัญญาผลตอบแทนสูง ได้แน่ ไม่มีความเสี่ยง", "ให้ถอนกำไรได้ช่วงแรก แล้วชวนลงเพิ่ม",
                      "ใช้รูปคนดังหรือกลุ่มไลน์ที่มีแต่คนชม"],
            "do": ["เช็กชื่อบริษัทกับ ก.ล.ต. หรือแบงก์ชาติก่อนโอน", "ผลตอบแทนสูงผิดปกติคือสัญญาณอันตราย",
                   "อย่าโอนเงินเพิ่มเพื่อ \"ปลดล็อก\" กำไร"],
        },
        "en": {
            "label": "Investment scams / Ponzi schemes",
            "flags": ["Promises of high, sure returns with no risk",
                      "Early withdrawals work, then you are pushed to put in more",
                      "Celebrity photos, or a LINE group full of praise"],
            "do": ["Check the company with the SEC or the Bank of Thailand before paying",
                   "Unusually high returns are a warning sign",
                   "Never pay more to \"unlock\" your profits"],
        },
    },
    {
        "id": "loan",
        "query": '"แอปเงินกู้" OR "เงินกู้ออนไลน์ หลอก" OR "สินเชื่อปลอม"',
        "keywords": ["เงินกู้", "แอปกู้", "กู้เงิน", "สินเชื่อ", "ค่าธรรมเนียมก่อนกู้", "ทวงหนี้"],
        "th": {
            "label": "เงินกู้ออนไลน์ปลอม",
            "flags": ["อนุมัติง่าย ไม่เช็กเครดิต", "ให้จ่ายค่าธรรมเนียมหรือค่าค้ำประกันก่อนได้เงิน",
                      "ขอเข้าถึงรายชื่อและรูปในมือถือ"],
            "do": ["ผู้ให้กู้ถูกกฎหมายไม่เก็บเงินก่อนปล่อยกู้", "เช็กรายชื่อผู้ให้บริการที่แบงก์ชาติอนุญาต",
                   "ไม่ติดตั้งแอปกู้นอก App Store / Google Play"],
        },
        "en": {
            "label": "Fake online loans",
            "flags": ["Easy approval with no credit check", "You must pay a fee or deposit before the money comes",
                      "The app asks for your contacts and photos"],
            "do": ["Legal lenders never charge before paying out", "Check the Bank of Thailand's list of licensed lenders",
                   "Do not install loan apps from outside the official app stores"],
        },
    },
    {
        "id": "romance",
        "query": '"หลอกรัก" OR "โรแมนซ์สแกม" OR "romance scam"',
        "keywords": ["หลอกรัก", "โรแมนซ์", "romance", "หลอกให้รัก", "แฟนออนไลน์"],
        "th": {
            "label": "หลอกรัก (Romance scam)",
            "flags": ["คุยดีมากแต่ไม่ยอมวิดีโอคอล", "มีเหตุฉุกเฉินหรือส่งของขวัญมาแต่ต้องจ่ายภาษี",
                      "ชวนลงทุนด้วยกัน"],
            "do": ["ไม่โอนเงินให้คนที่ไม่เคยเจอตัวจริง", "ค้นรูปโปรไฟล์ด้วย Google Lens", "เล่าให้คนใกล้ตัวฟังก่อนตัดสินใจ"],
        },
        "en": {
            "label": "Romance scams",
            "flags": ["Very sweet but never agrees to a video call", "A sudden emergency, or a gift that needs a tax paid",
                      "Invites you to invest together"],
            "do": ["Never send money to someone you have not met in person", "Search their profile photo with Google Lens",
                   "Tell someone close to you before you decide"],
        },
    },
    {
        "id": "shopping",
        "query": '"หลอกขาย" OR "ซื้อของออนไลน์ ไม่ได้ของ" OR "ร้านค้าออนไลน์ปลอม"',
        "keywords": ["หลอกขาย", "ซื้อของออนไลน์", "ไม่ได้ของ", "ร้านปลอม", "เพจปลอม", "พรีออเดอร์", "ขายของออนไลน์"],
        "th": {
            "label": "หลอกขายของออนไลน์",
            "flags": ["ราคาถูกกว่าตลาดมาก", "ให้โอนเข้าบัญชีบุคคล ไม่รับเก็บเงินปลายทาง", "เพจเพิ่งเปิด รีวิวน้อยหรือดูปลอม"],
            "do": ["เช็กชื่อและเลขบัญชีคนขายที่ blacklistseller.com", "ซื้อผ่านแพลตฟอร์มที่มีระบบคุ้มครองผู้ซื้อ",
                   "ไม่ได้ของ ร้องเรียน 1212 และแจ้งความออนไลน์"],
        },
        "en": {
            "label": "Online shopping scams",
            "flags": ["Far cheaper than the market price", "Pay into a personal account, no cash on delivery",
                      "A new page with few or fake-looking reviews"],
            "do": ["Look up the seller's name and account number on blacklistseller.com",
                   "Buy on platforms with buyer protection", "If nothing arrives, report to 1212 and file a police report online"],
        },
    },
    {
        "id": "job",
        "query": '"หลอกทำงาน" OR "งานออนไลน์ หลอก" OR "รับจ้างกดไลก์"',
        "keywords": ["หลอกทำงาน", "งานออนไลน์", "รายได้เสริม", "กดไลก์", "ทำภารกิจ", "งานต่างประเทศ",
                     "หลอกไปทำงาน", "รับสมัครงาน"],
        "th": {
            "label": "หลอกทำงานออนไลน์ / ทำภารกิจ",
            "flags": ["งานง่าย รายได้ดี แค่กดไลก์หรือรีวิว", "ได้เงินจริงช่วงแรก แล้วให้โอนเงินเพื่อรับงานใหญ่",
                      "ชวนไปทำงานต่างประเทศ ออกค่าเดินทางให้"],
            "do": ["งานจริงไม่ให้คนสมัครจ่ายเงินก่อน", "ตรวจสอบบริษัทจัดหางานกับกรมการจัดหางาน",
                   "หยุดทันทีเมื่อถูกขอให้โอนเพื่อ \"ถอนเงิน\""],
        },
        "en": {
            "label": "Fake jobs / task scams",
            "flags": ["Easy work, good pay, just like or review things",
                      "Small payouts at first, then you must pay to unlock bigger tasks",
                      "A job abroad with travel paid for you"],
            "do": ["Real jobs never ask applicants to pay first", "Check recruitment agencies with the Department of Employment",
                   "Stop as soon as you are asked to pay to \"withdraw\""],
        },
    },
    {
        "id": "phishing",
        "query": '"SMS ปลอม" OR "ลิงก์ปลอม" OR "แอปดูดเงิน"',
        "keywords": ["sms", "เอสเอ็มเอส", "ลิงก์", "ลิ้งก์", "แอปดูดเงิน", "ดูดเงิน", "apk", "แอปรีโมท",
                     "รีโมทมือถือ", "qr", "คิวอาร์", "ฟิชชิ่ง", "phishing", "แอปปลอม"],
        "th": {
            "label": "SMS / ลิงก์ปลอม / แอปดูดเงิน",
            "flags": ["SMS หรือไลน์บอกว่าได้รางวัล ค่าไฟคืน หรือบัญชีมีปัญหา", "ให้กดลิงก์หรือติดตั้งแอปนอก Store",
                      "ขอให้เปิดสิทธิ์ช่วยการเข้าถึง (Accessibility)"],
            "do": ["ไม่กดลิงก์ในข้อความ เข้าแอปทางการเอง", "ไม่ติดตั้งไฟล์ .apk ที่คนส่งมา",
                   "ถ้าเผลอติดตั้ง ปิดเน็ต/โหมดเครื่องบิน แล้วโทรธนาคาร"],
        },
        "en": {
            "label": "Fake SMS / links / money-draining apps",
            "flags": ["An SMS or LINE message about a prize, a refund, or a problem with your account",
                      "It asks you to tap a link or install an app from outside the store",
                      "The app asks for Accessibility permission"],
            "do": ["Never tap links in messages; open the official app yourself", "Never install .apk files people send you",
                   "If you installed one, switch to airplane mode and call your bank"],
        },
    },
    {
        "id": "takeover",
        "query": '"แฮกไลน์" OR "แฮกเฟซบุ๊ก" OR "ปลอมเป็นเพื่อน ยืมเงิน"',
        "keywords": ["แฮก", "hack", "ยืมเงิน", "สวมรอย", "ปลอมเป็นเพื่อน", "แอบอ้างเป็นเพื่อน", "บัญชีถูก"],
        "th": {
            "label": "แฮกบัญชี / ปลอมเป็นคนรู้จักยืมเงิน",
            "flags": ["เพื่อนทักมายืมเงินด่วน ให้โอนเข้าบัญชีคนอื่น", "ขอรหัส OTP ที่ส่งไปในมือถือคุณ",
                      "รูปและชื่อเหมือนเพื่อนแต่เป็นบัญชีใหม่"],
            "do": ["โทรหาเพื่อนด้วยเบอร์เดิมก่อนโอน", "ห้ามบอก OTP กับใคร", "เปิดยืนยันตัวตนสองชั้นในไลน์และเฟซบุ๊ก"],
        },
        "en": {
            "label": "Hacked accounts / fake friends asking for money",
            "flags": ["A friend urgently asks to borrow money, paid into someone else's account",
                      "They ask for the OTP code sent to your phone", "Same name and photo as your friend, but a new account"],
            "do": ["Call your friend on their usual number before paying", "Never share an OTP with anyone",
                   "Turn on two-step verification in LINE and Facebook"],
        },
    },
    {
        "id": "mule",
        "query": '"บัญชีม้า" OR "ซิมม้า" OR "รับจ้างเปิดบัญชี"',
        "keywords": ["บัญชีม้า", "ซิมม้า", "รับจ้างเปิดบัญชี", "เปิดบัญชีให้", "ขายบัญชี", "เช่าบัญชี"],
        "th": {
            "label": "บัญชีม้า / ซิมม้า",
            "flags": ["มีคนจ้างเปิดบัญชีหรือซิมให้ แลกเงินไม่กี่ร้อย", "ขอยืมหรือเช่าบัญชีธนาคารของคุณ",
                      "ให้รับเงินแล้วโอนต่อ"],
            "do": ["เจ้าของบัญชีม้ามีความผิดตามกฎหมาย แม้ไม่ได้หลอกเอง", "ไม่ให้ใครยืมบัญชีหรือซิม",
                   "บัญชีม้าจะถูกระงับและอาจโดนดำเนินคดี"],
        },
        "en": {
            "label": "Money-mule accounts and SIMs",
            "flags": ["Someone pays you a few hundred baht to open a bank account or SIM",
                      "They want to borrow or rent your bank account", "You receive money and pass it on"],
            "do": ["Mule account owners break the law even if they did not scam anyone",
                   "Never lend your account or SIM", "Mule accounts get suspended and owners can be prosecuted"],
        },
    },
    {
        "id": "deepfake",
        "query": '"deepfake" OR "ดีปเฟก" OR "AI ปลอมเสียง" OR "เอไอ หลอก"',
        "keywords": ["deepfake", "ดีปเฟก", "ดีพเฟค", "ปลอมเสียง", "ปลอมหน้า", "เอไอ", "ai"],
        "th": {
            "label": "Deepfake / AI ปลอมหน้าและเสียง",
            "flags": ["วิดีโอคนดังชวนลงทุนหรือขายของ", "เสียงหรือวิดีโอคอลเหมือนคนรู้จัก แต่ขอเงินด่วน",
                      "ภาพหรือปากขยับไม่ตรงเสียง"],
            "do": ["ตั้งรหัสลับในครอบครัวไว้ถามเวลามีคนขอเงิน", "วางสายแล้วโทรกลับเบอร์ที่รู้จัก",
                   "อย่าเชื่อคลิปคนดังชวนลงทุน เช็กจากเพจทางการ"],
        },
        "en": {
            "label": "Deepfakes / AI-faked faces and voices",
            "flags": ["A video of a celebrity pushing an investment or product",
                      "A voice or video call that sounds like someone you know, asking for money fast",
                      "Lips or face that do not match the voice"],
            "do": ["Agree a family code word to ask when someone wants money", "Hang up and call back on a number you know",
                   "Do not trust celebrity investment clips; check their official page"],
        },
    },
]

OTHER = {
    "id": "other",
    "th": {"label": "กลโกงอื่น ๆ", "flags": [], "do": []},
    "en": {"label": "Other scams", "flags": [], "do": []},
}

BY_ID = {t["id"]: t for t in TYPES + [OTHER]}
