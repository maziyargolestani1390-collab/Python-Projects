<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Personal%20Profile%20Card&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Personal Profile Card banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Personal Profile Card | کارت شخصی

[فارسی](#فارسی) · [English](#english)

A beginner-friendly desktop profile card built with Python and Tkinter.

## فارسی

### معرفی پروژه
این برنامه یک کارت معرفی شخصی در قالب پنجره دسکتاپ می‌سازد. کارت شامل نام، عنوان شغلی، فهرست مهارت‌ها و یک دکمه با عنوان «Visit Portfolio» است.

### امکانات و مفاهیم
- ساخت رابط گرافیکی با Tkinter
- استفاده از `Frame` و `Label`
- تنظیم رنگ پس‌زمینه، رنگ متن و فونت
- استفاده از `tkinter.font.Font` برای تعریف فونت‌های جداگانه
- قرار دادن کارت در مرکز پنجره با `place`

### پیش‌نیازها
- Python 3
- Tkinter

### اجرا
```bash
python main.py
```

در بعضی سیستم‌ها از `python3 main.py` استفاده کنید.

### نکات نسخه فعلی
- متن مهارت‌ها در کد بدون جداکننده خطی بین موارد نوشته شده است؛ بنابراین ممکن است موارد پشت سر هم نمایش داده شوند. برای نمایش هر مهارت در خط جدا، باید در انتهای هر رشته `\n` اضافه شود.
- دکمه «Visit Portfolio» در نسخه فعلی فقط نمایش داده می‌شود و هنوز به وب‌سایت یا صفحه‌ای متصل نیست.
- نام و عنوان نمایشی همان مقادیری هستند که در کد منبع تعریف شده‌اند.

---

## English

### Overview
This application creates a personal profile card in a desktop window. The card displays a name, professional title, a skills section, and a button labeled "Visit Portfolio".

### Features and concepts
- Builds a GUI with Tkinter
- Uses `Frame` and `Label` widgets
- Styles background colors, text colors, and fonts
- Defines reusable font objects with `tkinter.font.Font`
- Centers the card with the `place` geometry manager

### Requirements
- Python 3
- Tkinter

### Run
```bash
python main.py
```

Use `python3 main.py` on systems where that is the configured command.

### Notes about this version
- The skill strings do not currently contain newline separators, so the items may appear joined together. Add `\n` after each item to display them on separate lines.
- The "Visit Portfolio" button is currently visual only; it is not connected to a website or portfolio URL.
- The displayed name and title are the values defined in the source code.

---

## Project structure | ساختار پروژه

```text
04_Personal_Profile_Card/
├── main.py
└── README.md
```

## Learning goals | اهداف آموزشی
- Creating and styling a Tkinter window
- Organizing widgets inside a Frame
- Working with fonts and colors
- Positioning widgets with the `place` geometry manager
