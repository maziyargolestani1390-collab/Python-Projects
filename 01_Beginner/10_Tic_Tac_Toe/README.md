<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Tic-Tac-Toe&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Tic-Tac-Toe banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Tic-Tac-Toe | بازی دوز

## فارسی

### معرفی
یک بازی دونفرهٔ دوز با رابط گرافیکی ساده که با Tkinter و Python ساخته شده است. بازیکنان به‌نوبت خانه‌های صفحهٔ ۳×۳ را انتخاب می‌کنند؛ بازیکن X شروع‌کننده است.

### امکانات
- صفحهٔ بازی ۳×۳ با دکمه‌های گرافیکی
- بازی دونفره روی یک دستگاه
- جابه‌جایی نوبت بین X و O
- تشخیص هشت حالت ممکن برای برد (سه ردیف، سه ستون و دو قطر)
- تشخیص تساوی پس از پر شدن همهٔ خانه‌ها
- نمایش نتیجه با پنجرهٔ پیام
- شروع خودکار دور جدید پس از اعلام برد یا تساوی

### پیش‌نیازها
- Python 3
- Tkinter (معمولاً همراه نصب استاندارد Python ارائه می‌شود)
- بدون نیاز به کتابخانهٔ خارجی

### اجرا
در ترمینال، از پوشهٔ پروژه دستور زیر را اجرا کنید:

```bash
python main.py
```

### نکات و محدودیت‌های نسخه فعلی
- بازی فقط دونفره و محلی است و حریف کامپیوتری ندارد.
- نوبت فعلی به‌صورت جداگانه در رابط نمایش داده نمی‌شود؛ علامت X یا O در خانه‌ها مشخص‌کنندهٔ بازیکن است.
- پس از برد یا تساوی، صفحه به‌صورت خودکار پاک می‌شود و بازی جدید آغاز می‌شود.
- دکمهٔ شروع مجدد مستقل یا شمارندهٔ امتیاز وجود ندارد.
- اندازه و چیدمان رابط کاربری ساده و ثابت است.

### ساختار پروژه
- `main.py` — کد اصلی بازی
- `README.md` — مستندات فارسی و انگلیسی

### اهداف آموزشی
تمرین ساخت رابط گرافیکی با Tkinter، مدیریت رویداد کلیک، فهرست‌ها، حلقه‌ها، توابع، متغیرهای سراسری، شرط‌ها و منطق تشخیص برنده.

---

## English

### Overview
A simple graphical two-player Tic-Tac-Toe game built with Python and Tkinter. Players take turns selecting cells on a 3×3 board, with X playing first.

### Features
- A graphical 3×3 board made of buttons
- Local two-player gameplay
- Alternating turns between X and O
- Checks all eight winning combinations
- Detects a draw when the board is full
- Displays the result in a message box
- Automatically starts a fresh round after a win or draw

### Requirements
- Python 3
- Tkinter (usually included with standard Python installations)
- No third-party packages required

### Run
Open a terminal in the project directory and run:

```bash
python main.py
```

### Current Version Notes and Limitations
- This is a local two-player game; there is no computer opponent.
- The current turn is not displayed separately in the interface.
- The board is automatically cleared after a win or draw.
- There is no dedicated restart button or score counter.
- The interface uses a simple, fixed layout.

### Project Structure
- `main.py` — Main game source code
- `README.md` — Persian and English documentation

### Learning Goals
Practice building a Tkinter GUI, handling button-click events, using lists, loops, functions, global variables, conditional logic, and implementing win detection.
