<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Registration%20Form&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Registration Form banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# Registration Form | فرم ثبت‌نام

A simple graphical registration form built with Python and Tkinter. The user enters personal and account details, then clicks the registration button to see a confirmation dialog.

یک فرم ثبت‌نام گرافیکی ساده با استفاده از Python و کتابخانه Tkinter. کاربر اطلاعات فردی و حساب کاربری را وارد می‌کند و با فشردن دکمه «ثبت‌نام»، پنجره تأیید اطلاعات نمایش داده می‌شود.

## Features | امکانات

- Input fields for first name and last name | فیلدهای نام و نام خانوادگی
- Fields for age, phone number, and email | دریافت سن، شماره تماس و ایمیل
- Username and masked password fields | دریافت نام کاربری و رمز عبور به‌صورت مخفی
- Registration confirmation dialog | نمایش پیام تأیید ثبت‌نام

## Requirements | پیش‌نیازها

- Python 3
- Tkinter (usually included with standard Python installations)

## Run | اجرا

From this project directory, run:

```bash
python main.py
```

در ترمینال و از مسیر پوشه پروژه دستور زیر را اجرا کنید:

```bash
python main.py
```

## How It Works | نحوه کار

The `submit()` function reads the values from the entry fields and displays the entered details in a Tkinter message box. The password field masks characters while typing; the password is not included in the confirmation message.

تابع `submit()` اطلاعات فیلدها را دریافت می‌کند و آن‌ها را در پنجره پیام نمایش می‌دهد. کاراکترهای رمز عبور هنگام تایپ مخفی هستند و خود رمز عبور در پیام تأیید نمایش داده نمی‌شود.

## Notes About the Current Version | نکات نسخه فعلی

- This is a learning/demo interface, not a complete account registration system.
- No input validation is implemented (for example, age, phone number, or email format are not checked).
- No information is saved to a file or database; the confirmation is only shown on screen.
- The entered personal details are displayed in a message box. Avoid using real or sensitive personal information in demonstrations.
- The password is masked in the input field, but this project does not implement password hashing, secure storage, or authentication.
- The `password` variable is read but is not otherwise used.

- این پروژه یک رابط نمایشی و آموزشی است و یک سامانه کامل ایجاد حساب کاربری نیست.
- اعتبارسنجی ورودی‌ها انجام نمی‌شود؛ برای مثال سن، شماره تماس و قالب ایمیل بررسی نمی‌شوند.
- اطلاعات در فایل یا پایگاه داده ذخیره نمی‌شوند و فقط پیام تأیید روی صفحه نمایش داده می‌شود.
- اطلاعات فردی واردشده در پنجره پیام نشان داده می‌شوند؛ برای آزمایش از اطلاعات واقعی یا حساس استفاده نکنید.
- رمز عبور در فیلد ورودی مخفی است، اما هش‌کردن رمز، ذخیره‌سازی امن یا احراز هویت در این پروژه پیاده‌سازی نشده است.
- متغیر `password` دریافت می‌شود، اما در ادامه برنامه استفاده نمی‌شود.

## Project Structure | ساختار پروژه

```text
05_Registration_Form/
├── main.py
└── README.md
```

## Learning Goals | اهداف آموزشی

- Creating Tkinter labels, entry fields, and buttons | ساخت Label، فیلدهای Entry و دکمه در Tkinter
- Reading user input with `get()` | دریافت ورودی کاربر با متد `get()`
- Connecting a button to a callback function | اتصال دکمه به یک تابع
- Displaying messages with `messagebox` | نمایش پیام با messagebox
