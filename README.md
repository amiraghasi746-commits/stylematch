# StyleMatch 👔👗

**AI-assisted outfit recommendation engine** — turn your wardrobe into smart, ready-made outfit suggestions based on color theory, formality, season, and occasion.

سیستمی هوشمند که با استفاده از تئوری رنگ، سطح رسمیت لباس، فصل و موقعیت، از میان لباس‌های شما بهترین ترکیب‌های تیپ را پیشنهاد می‌دهد.

![CI](https://github.com/YOUR_USERNAME/stylematch/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## 🇬🇧 English

### What it does

StyleMatch manages your digital wardrobe and recommends outfit combinations by scoring:

- **Color harmony** — hue-based color theory (complementary, analogous, neutral pairings)
- **Formality match** — avoids pairing a formal blazer with gym shorts
- **Season fit** — matches items to the current season
- **Occasion fit** — work, party, date, sport, travel, everyday, formal event
- **Pattern clash avoidance** — penalizes stacking multiple bold patterns
- **Favorites bonus** — slightly favors items you've marked as favorites

An **optional AI advisor** (powered by the Anthropic Claude API) can turn the numeric score into a short, friendly natural-language explanation of why an outfit works — in Persian or English. This is entirely optional: the core engine is 100% rule-based, pure Python, and needs no API key or internet connection.

### Project structure

```
stylematch/
├── stylematch/
│   ├── __init__.py         # Public API
│   ├── models.py           # ClothingItem & Wardrobe data models
│   ├── color_theory.py     # Hue-based color pairing rules
│   ├── recommender.py      # Outfit generation & scoring engine
│   ├── ai_advisor.py        # Optional Claude API integration
│   └── cli.py               # Command-line interface
├── tests/                    # Unit tests (pytest)
├── data/sample_wardrobe.json # Example wardrobe for demos
├── .github/workflows/ci.yml # GitHub Actions CI
├── requirements.txt
├── setup.py
└── LICENSE
```

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/stylematch.git
cd stylematch
pip install -r requirements.txt   # only needed for the optional AI advisor + tests
```

No installation is required to use the core engine — it only relies on the Python standard library.

### Quick start (CLI)

```bash
# Add items to your wardrobe (creates wardrobe.json)
python -m stylematch.cli add "Oxford Shirt" --type top --color white --formality business --occasions work
python -m stylematch.cli add "Slim Chinos" --type bottom --color navy --formality smart_casual --occasions work date
python -m stylematch.cli add "Leather Derby" --type shoes --color brown --formality business --occasions work

# List everything
python -m stylematch.cli list

# Get recommendations
python -m stylematch.cli recommend --occasion work --season winter --top-n 3

# Get recommendations with an AI-generated explanation (requires ANTHROPIC_API_KEY)
export ANTHROPIC_API_KEY=sk-ant-...
python -m stylematch.cli recommend --occasion party --ai --lang en
```

### Quick start (Python API)

```python
from stylematch import Wardrobe, OutfitRecommender, Occasion, Season

wardrobe = Wardrobe.load("data/sample_wardrobe.json")
recommender = OutfitRecommender(wardrobe)

outfits = recommender.recommend(occasion=Occasion.WORK, season=Season.WINTER, top_n=3)
for outfit in outfits:
    print(outfit.score, outfit.describe())
```

### Running tests

```bash
pytest tests/ -v
```

### How the scoring works

Each candidate outfit gets a weighted score (0–1):

| Component        | Weight |
|-------------------|--------|
| Color harmony      | 35%   |
| Formality match     | 25%   |
| Season fit          | 15%   |
| Occasion fit        | 15%   |
| Pattern clash penalty | subtracted |
| Favorites bonus     | added  |

### Roadmap ideas

- Image-based item recognition (upload a photo, auto-detect color/type)
- Web UI / mobile companion app
- Weather API integration for automatic season/temperature-aware suggestions
- Outfit history to avoid repeating the same combination too often

---

## 🇮🇷 فارسی

### این پروژه چه کاری انجام می‌دهد؟

StyleMatch کمد لباس دیجیتال شما را مدیریت می‌کند و بر اساس چند معیار، بهترین ترکیب‌های لباس (تیپ) را پیشنهاد می‌دهد:

- **هماهنگی رنگ** — بر اساس تئوری رنگ (رنگ‌های مکمل، نزدیک به هم، و رنگ‌های خنثی)
- **تناسب رسمیت** — از ترکیب یک کت رسمی با شلوارک ورزشی جلوگیری می‌کند
- **تناسب فصل** — لباس‌ها را با فصل جاری تطبیق می‌دهد
- **تناسب موقعیت** — کار، مهمانی، قرار ملاقات، ورزش، سفر، روزمره، رویداد رسمی
- **جلوگیری از تداخل طرح‌ها** — از ترکیب چند طرح پررنگ با هم جلوگیری می‌کند
- **امتیاز اضافه برای موارد مورد علاقه**

یک **مشاور هوش مصنوعی اختیاری** (با استفاده از Anthropic Claude API) می‌تواند امتیاز عددی را به یک توضیح کوتاه و دوستانه به زبان فارسی یا انگلیسی تبدیل کند. این بخش کاملاً اختیاری است؛ موتور اصلی صد در صد مبتنی بر قوانین است، فقط از پایتون استاندارد استفاده می‌کند و نیازی به کلید API یا اینترنت ندارد.

### ساختار پروژه

```
stylematch/
├── stylematch/
│   ├── __init__.py         # API عمومی
│   ├── models.py           # مدل‌های داده لباس و کمد
│   ├── color_theory.py     # قوانین ترکیب رنگ
│   ├── recommender.py      # موتور تولید و امتیازدهی تیپ
│   ├── ai_advisor.py        # اتصال اختیاری به Claude API
│   └── cli.py               # رابط خط فرمان
├── tests/                    # تست‌های واحد (pytest)
├── data/sample_wardrobe.json # نمونه کمد لباس برای دمو
├── .github/workflows/ci.yml # CI با گیت‌هاب اکشن
├── requirements.txt
├── setup.py
└── LICENSE
```

### نصب

```bash
git clone https://github.com/YOUR_USERNAME/stylematch.git
cd stylematch
pip install -r requirements.txt   # فقط برای مشاور هوش مصنوعی و اجرای تست‌ها لازم است
```

برای استفاده از موتور اصلی، هیچ نصبی لازم نیست؛ فقط از کتابخانه استاندارد پایتون استفاده می‌کند.

### شروع سریع (خط فرمان)

```bash
# افزودن لباس به کمد (فایل wardrobe.json ساخته می‌شود)
python -m stylematch.cli add "پیراهن آکسفورد" --type top --color white --formality business --occasions work
python -m stylematch.cli add "شلوار چینو" --type bottom --color navy --formality smart_casual --occasions work date
python -m stylematch.cli add "کفش چرم" --type shoes --color brown --formality business --occasions work

# نمایش همه موارد
python -m stylematch.cli list

# دریافت پیشنهاد تیپ
python -m stylematch.cli recommend --occasion work --season winter --top-n 3

# دریافت پیشنهاد همراه با توضیح هوش مصنوعی (نیاز به ANTHROPIC_API_KEY)
export ANTHROPIC_API_KEY=sk-ant-...
python -m stylematch.cli recommend --occasion party --ai --lang fa
```

### شروع سریع (کد پایتون)

```python
from stylematch import Wardrobe, OutfitRecommender, Occasion, Season

wardrobe = Wardrobe.load("data/sample_wardrobe.json")
recommender = OutfitRecommender(wardrobe)

outfits = recommender.recommend(occasion=Occasion.WORK, season=Season.WINTER, top_n=3)
for outfit in outfits:
    print(outfit.score, outfit.describe())
```

### اجرای تست‌ها

```bash
pytest tests/ -v
```

### نحوه امتیازدهی

هر تیپ پیشنهادی امتیازی بین ۰ تا ۱ می‌گیرد که ترکیبی وزن‌دار از موارد زیر است:

| بخش | وزن |
|------|------|
| هماهنگی رنگ | ۳۵٪ |
| تناسب رسمیت | ۲۵٪ |
| تناسب فصل | ۱۵٪ |
| تناسب موقعیت | ۱۵٪ |
| جریمه تداخل طرح | کسر می‌شود |
| امتیاز اضافه موارد مورد علاقه | اضافه می‌شود |

### ایده‌های آینده

- تشخیص خودکار نوع و رنگ لباس از روی عکس
- رابط وب یا اپلیکیشن موبایل
- اتصال به API آب‌وهوا برای پیشنهاد بر اساس دما
- تاریخچه تیپ‌ها برای جلوگیری از تکرار زیاد یک ترکیب

---

## License / مجوز

MIT — see [LICENSE](LICENSE)
