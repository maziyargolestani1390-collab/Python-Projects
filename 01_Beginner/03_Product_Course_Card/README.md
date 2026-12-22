<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Product%20%26%20Course%20Card&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Product & Course Card banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Product Card | کارت محصول

[فارسی](#فارسی) · [English](#english)

A beginner-level desktop GUI project built with Python and Tkinter. It displays a course product card and shows a confirmation dialog when the user clicks the purchase button.

## فارسی

### معرفی پروژه
این برنامه یک کارت معرفی محصول برای «دوره آموزش پایتون» نمایش می‌دهد. اطلاعاتی مانند نام دوره، مدرس، قیمت، مدت، سطح و توضیحات در پنجره قرار گرفته‌اند. با کلیک روی دکمه «خرید دوره»، یک پیام تأیید نمایشی نشان داده می‌شود.

### امکانات
- طراحی پنجره و کارت محصول با Tkinter
- نمایش عنوان و مشخصات دوره
- دکمه خرید با پنجره پیام (messagebox)
- استفاده از رنگ، فونت و چیدمان ویجت‌ها

### پیش‌نیازها
- Python 3
- Tkinter (معمولاً همراه Python نصب است؛ در برخی توزیع‌های لینوکس ممکن است نصب جداگانه لازم باشد.)

### اجرا
در پوشه پروژه دستور زیر را اجرا کنید:

```bash
python main.py
```

در بعضی سیستم‌ها:

```bash
python3 main.py
```

### نکته مهم
دکمه «خرید دوره» فقط یک پیام نمایشی نشان می‌دهد و به درگاه پرداخت، سامانه فروش یا ثبت سفارش واقعی متصل نیست. قیمت و سایر اطلاعات، متن نمونه‌ای هستند که در کد تعریف شده‌اند.

---

## English

### Overview
This beginner desktop GUI application displays a product card for a Python course. It presents the course title, instructor, price, duration, level, and a short description. Clicking the purchase button opens an informational confirmation dialog.

### Features
- Builds a product card using Tkinter
- Displays course details
- Uses a button and Tkinter message box
- Demonstrates basic colors, fonts, and widget layout

### Requirements
- Python 3
- Tkinter (usually included with Python; some Linux distributions may require a separate package.)

### Run
From this project directory, execute:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

### Important note
The purchase button only displays a demo message. It does not connect to a payment gateway, store, or real order-processing system. The price and course details are sample text defined in the source code.

---

## Project structure | ساختار پروژه

```text
03_Product_Course_Card/
├── main.py
└── README.md
```

## Learning goals | اهداف آموزشی
- Creating a Tkinter window and Frame
- Displaying text with Label widgets
- Styling widgets with fonts and colors
- Handling button clicks with callback functions
- Showing dialogs with `messagebox`
