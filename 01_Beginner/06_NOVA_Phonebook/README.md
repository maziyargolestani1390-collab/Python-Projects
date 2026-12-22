<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=NOVA%20Phonebook&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="NOVA Phonebook banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-BEGINNER-0891B2?style=flat-square" alt="BEGINNER level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# NOVA Phonebook | دفترچه تلفن NOVA

A desktop contact-management application built with Python, Tkinter, and SQLite. It supports creating, viewing, searching, editing, and deleting personal or business contacts, with Persian/English interface text and dark/light themes.

یک برنامه دسکتاپ برای مدیریت مخاطبین با Python، Tkinter و SQLite. این برنامه امکان افزودن، مشاهده، جستجو، ویرایش و حذف مخاطبین شخصی یا تجاری را فراهم می‌کند و دارای رابط فارسی/انگلیسی و پوسته روشن/تیره است.

## Features | امکانات

- **Contact management (CRUD):** add, select, update, and delete contacts.
- **Persistent SQLite storage:** contact records remain available after the application closes.
- **Search:** search by name, last name, phone, mobile, national/company ID, address, and postal code.
- **Input checks:** phone number is required, checked for allowed characters and a digit count of 7–15, and must be unique.
- **Bilingual interface:** switch between Persian and English.
- **Themes:** switch between dark and light appearance.
- **Contact cards:** view saved contacts in a scrollable list.
- **Keyboard shortcuts:** Ctrl+F (search), Ctrl+N (new form), Ctrl+S (save), Esc (clear form), Delete (delete selected contact), and F2 (update selected contact).
- **Database migration:** adds missing contact columns to older database versions and copies legacy `first_name` values into `company_person` when applicable.

- **مدیریت کامل مخاطبین (CRUD):** افزودن، انتخاب، ویرایش و حذف مخاطب.
- **ذخیره‌سازی دائمی با SQLite:** اطلاعات پس از بستن برنامه نیز باقی می‌مانند.
- **جستجو:** جستجو بر اساس نام، نام خانوادگی، تلفن، همراه، کد ملی/شرکت، آدرس و کد پستی.
- **بررسی ورودی:** شماره تلفن الزامی است، کاراکترهای مجاز و تعداد ۷ تا ۱۵ رقم بررسی می‌شوند و شماره باید یکتا باشد.
- **رابط دوزبانه:** تغییر زبان بین فارسی و انگلیسی.
- **پوسته‌ها:** انتخاب ظاهر تیره یا روشن.
- **کارت‌های مخاطب:** نمایش مخاطبین در فهرست قابل پیمایش.
- **میانبرهای صفحه‌کلید:** Ctrl+F برای جستجو، Ctrl+N برای فرم جدید، Ctrl+S برای ذخیره، Esc برای پاک‌کردن فرم، Delete برای حذف مخاطب انتخاب‌شده و F2 برای ویرایش.
- **مهاجرت پایگاه داده:** افزودن ستون‌های موردنیاز به نسخه‌های قدیمی‌تر و انتقال مقدار `first_name` قدیمی به `company_person` در صورت وجود.

## Requirements | پیش‌نیازها

- Python 3
- Tkinter (typically included with Python; some Linux distributions package it separately)
- SQLite support through Python's standard-library `sqlite3` module

No third-party Python packages are required.

- Python نسخه ۳
- Tkinter (معمولاً همراه Python نصب می‌شود؛ در برخی توزیع‌های Linux باید جداگانه نصب شود)
- پشتیبانی SQLite از طریق ماژول استاندارد `sqlite3`

به کتابخانه جانبی Python نیاز نیست.

## Run | اجرا

Run the following command from this project's directory:

```bash
python main.py
```

برای اجرا، در ترمینال و از مسیر پوشه همین پروژه دستور زیر را وارد کنید:

```bash
python main.py
```

## Database Location | محل ذخیره پایگاه داده

The application creates its data directory in the current user's home directory:

```text
~/NOVA_PHONEBOOK/phonebook.db
```

The database is created automatically when the application starts.

برنامه پوشه داده را در مسیر خانگی کاربر ایجاد می‌کند:

```text
~/NOVA_PHONEBOOK/phonebook.db
```

پایگاه داده در اولین اجرای برنامه به‌صورت خودکار ساخته می‌شود.

## Contact Fields | اطلاعات مخاطب

- Company/person name | نام شرکت یا شخص
- Last name | نام خانوادگی
- Phone number (required and unique) | شماره تلفن (الزامی و یکتا)
- Mobile number | شماره همراه
- National/company ID | کد ملی شخص یا شرکت
- Address | آدرس
- Postal code | کد پستی

## Notes and Limitations | نکات و محدودیت‌ها

- The application stores contact information locally in an SQLite database; it does not synchronize data online.
- The database is not encrypted by this application. Contact details such as phone numbers, addresses, and national IDs may be sensitive. Use an appropriately protected operating-system account and secure backups.
- Phone validation checks allowed characters and the number of digits; it does not verify ownership or guarantee that a number is assigned or reachable.
- The minimum window size is 1080 × 700 pixels.
- The source code is preserved as supplied; this README documents its current behavior rather than claiming external testing of the graphical interface.

- برنامه اطلاعات مخاطبین را به‌صورت محلی در پایگاه داده SQLite ذخیره می‌کند و همگام‌سازی آنلاین ندارد.
- پایگاه داده توسط خود برنامه رمزنگاری نمی‌شود. اطلاعاتی مانند شماره تلفن، آدرس و کد ملی می‌توانند حساس باشند؛ از حساب کاربری امن سیستم‌عامل و نسخه پشتیبان محافظت‌شده استفاده کنید.
- اعتبارسنجی تلفن فقط کاراکترهای مجاز و تعداد ارقام را بررسی می‌کند؛ مالکیت شماره یا فعال‌بودن آن را تأیید نمی‌کند.
- حداقل اندازه پنجره ۱۰۸۰ در ۷۰۰ پیکسل است.
- کد منبع مطابق نسخه ارسالی حفظ شده است؛ این README رفتار فعلی آن را مستند می‌کند و به معنی تأیید اجرای گرافیکی روی همه سیستم‌ها نیست.

## Project Structure | ساختار پروژه

```text
06_NOVA_Phonebook/
├── main.py
└── README.md
```

## Learning Goals | اهداف آموزشی

- Building a multi-panel desktop interface with Tkinter
- Organizing application logic with classes
- Performing SQLite CRUD operations with parameterized SQL
- Searching and displaying database records
- Validating user input and handling duplicate records
- Managing UI themes and language dictionaries
- Handling database schema migration

- ساخت رابط دسکتاپ چندبخشی با Tkinter
- سازمان‌دهی منطق برنامه با کلاس‌ها
- انجام عملیات CRUD در SQLite با کوئری‌های پارامتری
- جستجو و نمایش رکوردهای پایگاه داده
- اعتبارسنجی ورودی و مدیریت رکوردهای تکراری
- مدیریت پوسته و واژه‌نامه‌های چندزبانه رابط کاربری
- آشنایی با مهاجرت ساختار پایگاه داده
