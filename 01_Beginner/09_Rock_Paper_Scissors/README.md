<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Rock%20Paper%20Scissors&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Rock Paper Scissors banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Rock Paper Scissors | سنگ، کاغذ، قیچی

## فارسی

### معرفی
یک بازی ساده و دونفره در محیط خط فرمان (Console) که با Python نوشته شده است. هر بازیکن یکی از گزینه‌های سنگ، کاغذ یا قیچی را وارد می‌کند و برنامه برنده یا مساوی را مشخص می‌کند.

### امکانات
- دریافت انتخاب دو بازیکن به‌صورت متوالی
- اعتبارسنجی انتخاب‌ها
- تشخیص برد بازیکن اول، برد بازیکن دوم و تساوی
- نمایش نتیجه و انتخاب‌های واردشده
- استفاده از ورودی و خروجی استاندارد Python

### پیش‌نیازها
- Python 3
- بدون نیاز به نصب کتابخانهٔ خارجی

### اجرا
در ترمینال وارد پوشه پروژه شوید و اجرا کنید:

```bash
python main.py
```

هر بازیکن یکی از کلمات `rock`، `paper` یا `scissors` را وارد کند.

### نکات و محدودیت‌های نسخه فعلی
- بازی فقط دونفره و محلی است؛ بازیکن دوم نیز روی همان دستگاه بازی می‌کند.
- پاک‌سازی صفحه با چاپ ۳۰ خط خالی انجام می‌شود و تضمین نمی‌کند انتخاب بازیکن اول در همه ترمینال‌ها پنهان بماند.
- ورودی‌ها با `lower()` به حروف کوچک تبدیل می‌شوند، اما فاصله‌های ابتدا و انتهای ورودی حذف نمی‌شوند.
- در صورت ورودی نامعتبر، برنامه پیام خطا می‌دهد و همچنان مقادیر واردشده را در بخش Results نمایش می‌دهد.
- امتیازدهی چند دور، انتخاب تصادفی رایانه و رابط گرافیکی در این نسخه وجود ندارد.

### ساختار پروژه
- `main.py` — کد اصلی بازی
- `README.md` — مستندات فارسی و انگلیسی

### اهداف آموزشی
تمرین `input()` و `print()`، شرط‌های `if/elif/else`، عملگرهای منطقی، مقایسه رشته‌ها و اعتبارسنجی ساده ورودی.

---

## English

### Overview
A small two-player command-line Rock Paper Scissors game written in Python. Each player enters rock, paper, or scissors, and the program determines the winner or a draw.

### Features
- Sequential input for two players
- Basic input validation
- Win and draw detection
- Displays both submitted choices and the result
- Uses Python's standard input and output

### Requirements
- Python 3
- No third-party packages required

### Run
Open a terminal in the project directory and run:

```bash
python main.py
```

Each player should enter one of: `rock`, `paper`, or `scissors`.

### Current Version Notes and Limitations
- This is a local two-player game; both players use the same device.
- The first player's choice is obscured by printing 30 blank lines, which does not guarantee privacy in every terminal.
- Input is converted to lowercase with `lower()`, but leading and trailing whitespace is not stripped.
- If a choice is invalid, the program displays an error and still prints the submitted values in the Results section.
- Score tracking, multiple rounds, computer opponents, and a graphical interface are not included.

### Project Structure
- `main.py` — Main game source code
- `README.md` — Persian and English documentation

### Learning Goals
Practice `input()`, `print()`, conditional statements, logical operators, string comparison, and basic input validation.
