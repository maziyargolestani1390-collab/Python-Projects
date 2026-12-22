<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Tkinter%20Calculator&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Tkinter Calculator banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Tkinter Calculator | ماشین‌حساب گرافیکی با Tkinter

[فارسی](#فارسی) · [English](#english)

A beginner-friendly desktop calculator built with Python's Tkinter GUI library.

یک ماشین‌حساب رومیزی ساده برای سطح مقدماتی که با کتابخانه گرافیکی Tkinter در پایتون ساخته شده است.

---

## فارسی

### معرفی
این برنامه یک ماشین‌حساب گرافیکی ساده است که عملیات اصلی ریاضی را از طریق دکمه‌ها انجام می‌دهد.

### امکانات
- رابط گرافیکی با Tkinter
- عملیات جمع، تفریق، ضرب و تقسیم
- دکمه پاک‌کردن ورودی (C)
- نمایش نتیجه در کادر ورودی
- نمایش پیام Error در صورت نامعتبر بودن محاسبه

### پیش‌نیازها
- Python 3
- کتابخانه Tkinter

Tkinter معمولاً همراه نصب استاندارد Python ارائه می‌شود. در برخی توزیع‌های لینوکس ممکن است لازم باشد بسته Tkinter را جداگانه نصب کنید؛ برای نمونه در Ubuntu/Debian:

```bash
sudo apt install python3-tk
```

### اجرا
در ترمینال وارد پوشه پروژه شوید و اجرا کنید:

```bash
python main.py
```

در بعضی سیستم‌ها باید از این دستور استفاده کنید:

```bash
python3 main.py
```

### روش استفاده
1. عدد اول را با دکمه‌ها وارد کنید.
2. عملگر موردنظر (+، -، * یا /) را انتخاب کنید.
3. عدد بعدی را وارد کنید.
4. برای محاسبه دکمه `=` را بزنید.
5. برای پاک‌کردن ورودی از دکمه `C` استفاده کنید.

### نکته فنی و امنیتی
نسخه فعلی کد برای محاسبه از تابع `eval()` استفاده می‌کند. این روش برای تمرین ساده مناسب به نظر می‌رسد، اما اجرای ورودی نامطمئن با `eval` می‌تواند خطر امنیتی داشته باشد. بنابراین این برنامه را فقط با ورودی‌های قابل اعتماد اجرا کنید. در نسخه‌های بعدی می‌توان محاسبه‌گر امن‌تری جایگزین کرد.

### ساختار پروژه
```text
01_Tkinter_Calculator/
├── main.py
└── README.md
```

---

## English

### Overview
This is a simple graphical desktop calculator that performs basic arithmetic operations through a button-based interface.

### Features
- Tkinter graphical user interface
- Addition, subtraction, multiplication, and division
- Clear input button (C)
- Displays calculation results in the entry field
- Displays an Error message when a calculation fails

### Requirements
- Python 3
- Tkinter

Tkinter is usually included with standard Python installations. On some Linux distributions, it may need to be installed separately. For Ubuntu/Debian:

```bash
sudo apt install python3-tk
```

### Run
Open a terminal in this project directory and run:

```bash
python main.py
```

Depending on your system, you may need:

```bash
python3 main.py
```

### How to use
1. Enter the first number using the buttons.
2. Select an operator (+, -, *, or /).
3. Enter the next number.
4. Press `=` to calculate.
5. Press `C` to clear the input.

### Technical and security note
The current source uses Python's `eval()` function to evaluate expressions. This is not safe for untrusted input because `eval()` can execute arbitrary Python expressions. Run this beginner version only with trusted input. A safer expression parser can be introduced in a future revision.

### Project structure
```text
01_Tkinter_Calculator/
├── main.py
└── README.md
```

## License
This project is part of the parent repository and is distributed under its MIT License.
