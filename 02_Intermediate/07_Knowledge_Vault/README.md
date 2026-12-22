<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=Knowledge%20Vault%204.0%20Pro&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="Knowledge Vault 4.0 Pro banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-INTERMEDIATE-0891B2?style=flat-square" alt="INTERMEDIATE level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# KNOWLEDGE VAULT 4.0 PRO
## گنجینهٔ دانش | دفترچهٔ شخصی مفاهیم کامپیوتر و ICDL

A bilingual desktop knowledge manager for organizing personal notes about computer basics, hardware, software, Windows, Microsoft Office, ICDL, networking, security, and programming.

یک نرم‌افزار دسکتاپ دوزبانه برای ثبت، دسته‌بندی و مدیریت یادداشت‌های آموزشی دربارهٔ مبانی کامپیوتر، سخت‌افزار، نرم‌افزار، ویندوز، مجموعهٔ Microsoft Office، مهارت‌های ICDL، شبکه، امنیت و برنامه‌نویسی.

## Features | امکانات

- **Bilingual interface:** Switch between Persian and English.
- **Note management:** Create, edit, delete, and duplicate notes.
- **Search and filters:** Search note titles, contents, and categories; filter by category.
- **Organization:** Built-in categories, custom categories, favorites, and recently modified notes.
- **Appearance:** Eight color themes and adjustable editor text size.
- **Automatic saving:** Changes are saved automatically, with a manual save shortcut.
- **Backup and restore:** Create a local backup and restore it when needed.
- **Import and export:** Import JSON notes and export knowledge to supported formats (JSON, TXT, and Markdown).
- **Dashboard:** View note statistics and recent knowledge.
- **Keyboard shortcuts:** Ctrl+N, Ctrl+S, Ctrl+F, Ctrl+D, Ctrl+Plus, Ctrl+Minus, Ctrl+0, Esc, and Delete.

- **رابط دوزبانه:** جابه‌جایی بین فارسی و انگلیسی.
- **مدیریت یادداشت‌ها:** ایجاد، ویرایش، حذف و تکثیر یادداشت.
- **جستجو و فیلتر:** جستجو در عنوان، محتوا و دسته‌بندی و فیلتر بر اساس دسته.
- **سازمان‌دهی:** دسته‌بندی‌های پیش‌فرض و سفارشی، علاقه‌مندی‌ها و یادداشت‌های اخیر.
- **شخصی‌سازی ظاهر:** هشت تم رنگی و امکان تغییر اندازهٔ متن.
- **ذخیره‌سازی خودکار:** ذخیرهٔ تغییرات به‌صورت خودکار و امکان ذخیرهٔ دستی.
- **پشتیبان‌گیری و بازیابی:** ساخت نسخهٔ پشتیبان محلی و بازیابی آن.
- **درون‌ریزی و برون‌بری:** ورود یادداشت‌های JSON و خروجی گرفتن در قالب‌های پشتیبانی‌شدهٔ JSON، TXT و Markdown.
- **داشبورد:** نمایش آمار یادداشت‌ها و دانش ثبت‌شده.
- **میانبرهای صفحه‌کلید:** میانبرهایی برای ایجاد، ذخیره، جستجو، تکثیر، تغییر اندازهٔ متن، پاک‌کردن جستجو و حذف یادداشت.

## Requirements | پیش‌نیازها

- Python 3.9 or newer recommended.
- Tkinter (usually included with standard Python installations; on some Linux distributions it may need to be installed separately).
- No third-party Python packages are required.

- نسخهٔ Python 3.9 یا جدیدتر پیشنهاد می‌شود.
- Tkinter (معمولاً همراه Python نصب است؛ در بعضی توزیع‌های لینوکس ممکن است نصب جداگانه لازم باشد).
- نیازی به نصب کتابخانهٔ جانبی Python نیست.

## Run | اجرا

1. Open a terminal in this project folder.
2. Run:

```bash
python main.py
```

در ترمینال وارد پوشهٔ پروژه شوید و دستور زیر را اجرا کنید:

```bash
python main.py
```

## Data and backup files | محل نگهداری اطلاعات

The application stores its data in JSON files in the process's current working directory:

- `knowledge_vault.json` — notes, categories, language, theme, and font-size settings.
- `knowledge_vault_backup.json` — backup created by the application.

برنامه اطلاعات را در فایل‌های JSON و در پوشهٔ کاری فعلی برنامه ذخیره می‌کند:

- `knowledge_vault.json` — یادداشت‌ها، دسته‌بندی‌ها، زبان، تم و اندازهٔ قلم.
- `knowledge_vault_backup.json` — فایل نسخهٔ پشتیبان.

**Important:** Keep backup copies in a safe location. The JSON files are plain text and are not encrypted. Do not store sensitive or confidential information in them unless you protect the files and the device appropriately.

**نکتهٔ مهم:** از فایل‌های پشتیبان در محل امنی نسخهٔ اضافی نگهداری کنید. فایل‌های JSON متن ساده هستند و رمزنگاری نشده‌اند؛ بنابراین اطلاعات حساس و محرمانه را بدون محافظت مناسب از فایل‌ها و دستگاه در آن‌ها ذخیره نکنید.

## Notes about the current version | نکات نسخهٔ فعلی

- The app is a local desktop application; it does not provide cloud synchronization or multi-user collaboration.
- The data and backup filenames are relative paths, so the storage location depends on the directory from which the application is launched.
- Importing data from untrusted JSON files should be done cautiously. Keep a backup before importing or restoring data.
- Tkinter GUI execution was not interactively tested in this environment; the submitted Python source passed a syntax compilation check.

- برنامه یک نرم‌افزار دسکتاپ محلی است و همگام‌سازی ابری یا همکاری چندکاربره ندارد.
- نام فایل‌های داده و پشتیبان مسیر نسبی دارند؛ بنابراین محل ذخیره به پوشه‌ای بستگی دارد که برنامه از آن اجرا می‌شود.
- فایل JSON ناشناس را با احتیاط وارد کنید و پیش از درون‌ریزی یا بازیابی، نسخهٔ پشتیبان داشته باشید.
- اجرای تعاملی رابط گرافیکی Tkinter در این محیط آزمایش نشده است؛ اما کد ارسالی از بررسی نحوی Python بدون خطا عبور کرد.

## Project structure | ساختار پروژه

```text
07_Knowledge_Vault/
├── main.py
└── README.md
```

## Learning goals | اهداف آموزشی

- Building a desktop GUI with Tkinter and ttk.
- Organizing a medium-sized application with a class.
- Working with JSON files and local persistence.
- Implementing search, filtering, and category management.
- Using callbacks, event bindings, and keyboard shortcuts.
- Managing themes, localization, and UI state.
- Handling file dialogs, imports, exports, and backups.

- ساخت رابط گرافیکی دسکتاپ با Tkinter و ttk.
- سازمان‌دهی یک برنامهٔ متوسط با استفاده از کلاس.
- کار با فایل‌های JSON و ذخیره‌سازی محلی.
- پیاده‌سازی جستجو، فیلتر و مدیریت دسته‌بندی‌ها.
- استفاده از callbackها، رویدادها و میانبرهای صفحه‌کلید.
- مدیریت تم‌ها، دوزبانگی و وضعیت رابط کاربری.
- کار با پنجره‌های انتخاب فایل، درون‌ریزی، برون‌بری و پشتیبان‌گیری.
