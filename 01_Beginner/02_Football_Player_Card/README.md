<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Football%20Player%20Card&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Football Player Card banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Football Player Card | کارت فوتبالی

[فارسی](#فارسی) · [English](#english)

A beginner-friendly desktop GUI project built with Python and Tkinter. It displays a simple football player profile card using labels and frames.

## فارسی

### معرفی پروژه
این برنامه یک کارت معرفی بازیکن فوتبال با استفاده از کتابخانه‌ی گرافیکی Tkinter می‌سازد. در نسخه‌ی فعلی، اطلاعات کریستیانو رونالدو شامل نام، کشور، باشگاه، پست و چند عنوان آماری در پنجره نمایش داده می‌شود.

### امکانات
- ساخت پنجره‌ی گرافیکی با Tkinter
- نمایش کارت سفید با کادر
- نمایش نام، کشور، باشگاه و پست بازیکن
- نمایش متن پایانی «Legend of Football»
- بدون نیاز به نصب کتابخانه‌ی جانبی

### پیش‌نیازها
- Python 3
- Tkinter (در بسیاری از نصب‌های Python همراه آن ارائه می‌شود؛ در برخی توزیع‌های لینوکس ممکن است لازم باشد جداگانه نصب شود.)

### اجرا
فایل `main.py` را اجرا کنید:

```bash
python main.py
```

در بعضی سیستم‌ها فرمان زیر لازم است:

```bash
python3 main.py
```

### نکته درباره تصویر و آمار
در کد فعلی، بخش بالایی کارت یک Label متنی با نام بازیکن است و تصویر واقعی بارگذاری نمی‌کند. اعداد و افتخارات نمایش‌داده‌شده عیناً از مقادیر واردشده در کد هستند و در این پروژه به‌عنوان داده‌های نمونه در نظر گرفته می‌شوند؛ لزوماً آمار به‌روز یا راستی‌آزمایی‌شده نیستند.

---

## English

### Overview
This project creates a simple football player profile card using Python's Tkinter GUI library. The current version displays Cristiano Ronaldo's name, country, club, position, and sample statistics in a desktop window.

### Features
- Creates a desktop window with Tkinter
- Displays a bordered white profile card
- Shows the player's name, country, club, and position
- Displays a short footer label: "Legend of Football"
- Requires no third-party Python packages

### Requirements
- Python 3
- Tkinter (included with many Python distributions; some Linux distributions may require a separate Tkinter package.)

### Run
Run the `main.py` file:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

### Image and statistics note
The top area is currently a text Label, not a loaded photograph. The displayed numbers and honors are copied from the values in the source code and should be treated as sample content, not necessarily current or independently verified statistics.

---

## Project structure | ساختار پروژه

```text
02_Football_Player_Card/
├── main.py
└── README.md
```

## Learning goals | اهداف آموزشی
- Creating a Tkinter window
- Using Frame and Label widgets
- Setting colors, fonts, padding, and layout
- Organizing a small GUI application
