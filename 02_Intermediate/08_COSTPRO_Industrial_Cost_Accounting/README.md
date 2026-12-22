<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=COSTPRO%20%C2%B7%20Industrial%20Cost%20Accounting&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="COSTPRO · Industrial Cost Accounting banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-INTERMEDIATE-0891B2?style=flat-square" alt="INTERMEDIATE level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../../../">← Repository home</a></p>

</div>

---

# COSTPRO — Industrial Cost Accounting
# کاست‌پرو — سیستم حسابداری صنعتی و بهای تمام‌شده

A desktop application for calculating job-order and process costs, storing records in SQLite, and exporting reports.

یک نرم‌افزار دسکتاپ برای محاسبه بهای تمام‌شده به روش سفارش کار و مرحله‌ای، ذخیره سوابق در SQLite و تهیه گزارش.

---

## Overview | معرفی

**COSTPRO** is a Tkinter-based industrial cost accounting application. It provides two costing workflows:

- **Job-order costing:** direct materials, direct labor, manufacturing overhead, total cost, unit cost, sales, and profit/loss.
- **Process costing:** weighted-average equivalent units for materials and conversion, cost per equivalent unit, completed production cost, and ending work-in-process (WIP) cost.

**COSTPRO** یک برنامه حسابداری صنعتی مبتنی بر Tkinter است و دو فرایند اصلی هزینه‌یابی را پوشش می‌دهد:

- **هزینه‌یابی سفارش کار:** مواد مستقیم، دستمزد مستقیم، سربار ساخت، کل هزینه، بهای هر واحد، فروش و سود یا زیان.
- **هزینه‌یابی مرحله‌ای:** محاسبه واحدهای معادل مواد و تبدیل با روش میانگین موزون، هزینه هر واحد معادل و تخصیص هزینه بین کالای تکمیل‌شده و موجودی در جریان ساخت پایان دوره.

## Features | امکانات

- Persian-language desktop interface with a dark theme.
- Job-order cost calculation and persistent record storage.
- Weighted-average process costing with separate material and conversion completion percentages.
- Input validation for required names, numeric values, non-negative amounts, completion percentages, and unit-flow reconciliation.
- Cost allocation check for process-cost calculations.
- Dashboard with job and process record counts, job costs, and job profits.
- History tables and record deletion.
- CSV export for the selected report category.
- Printable HTML report that can be saved as PDF through the browser's print dialog.
- SQLite database stored alongside the Python script.

- رابط گرافیکی فارسی با تم تیره.
- محاسبه و ذخیره سوابق هزینه‌یابی سفارش کار.
- هزینه‌یابی مرحله‌ای به روش میانگین موزون با درصد تکمیل جداگانه مواد و تبدیل.
- اعتبارسنجی ورودی‌های ضروری، مقادیر عددی و غیرمنفی، درصدهای تکمیل و تراز جریان واحدها.
- کنترل تخصیص هزینه‌ها در محاسبات مرحله‌ای.
- داشبورد شامل تعداد سوابق و مجموع هزینه و سود سفارش‌ها.
- نمایش سوابق و امکان حذف رکورد انتخاب‌شده.
- خروجی CSV برای نوع گزارش انتخاب‌شده.
- گزارش HTML قابل چاپ و امکان ذخیره آن به صورت PDF از پنجره چاپ مرورگر.
- ذخیره پایگاه داده SQLite در کنار فایل پایتون.

## Requirements | پیش‌نیازها

- Python 3.9 or later recommended.
- Tkinter (usually included with standard Python installations; some Linux distributions package it separately).
- No third-party Python packages are required.

- نسخه Python 3.9 یا جدیدتر پیشنهاد می‌شود.
- Tkinter (معمولاً همراه Python نصب است؛ در برخی توزیع‌های Linux باید جداگانه نصب شود).
- به کتابخانه جانبی Python نیازی نیست.

## Run | اجرا

1. Open a terminal in this project directory.
2. Run:

```bash
python main.py
```

۱. ترمینال را در پوشه پروژه باز کنید.
۲. دستور زیر را اجرا کنید:

```bash
python main.py
```

## Data storage | محل ذخیره اطلاعات

The application creates `costpro.db` in the same directory as `main.py`. The database contains the `job_costs` and `process_costs` tables.

برنامه فایل `costpro.db` را در همان پوشه `main.py` ایجاد می‌کند. این پایگاه داده شامل جدول‌های `job_costs` و `process_costs` است.

**Back up this database file regularly.** Removing or replacing it can result in loss of saved records.

**از فایل پایگاه داده نسخه پشتیبان تهیه کنید.** حذف یا جایگزینی این فایل ممکن است باعث از بین رفتن سوابق ثبت‌شده شود.

## Reports | گزارش‌ها

- CSV files are generated through a save-file dialog and use UTF-8 with BOM (`utf-8-sig`) for spreadsheet compatibility.
- The report feature creates an HTML file and opens it in the default browser. It does **not** create a PDF directly. To create a PDF, use the browser's Print command and select “Save as PDF”.

- فایل CSV از طریق پنجره ذخیره فایل ساخته می‌شود و با کدگذاری UTF-8 دارای BOM ذخیره می‌شود تا سازگاری بهتری با نرم‌افزارهای صفحه‌گسترده داشته باشد.
- بخش گزارش، فایل HTML تولید و آن را در مرورگر باز می‌کند؛ **فایل PDF مستقیماً تولید نمی‌شود.** برای ساخت PDF از گزینه چاپ مرورگر و سپس «Save as PDF» استفاده کنید.

## Notes and limitations | نکات و محدودیت‌های نسخه فعلی

- All monetary values are labelled and displayed in **Toman (تومان)**. Confirm the currency unit and accounting assumptions before using real business data.
- The process-costing calculation implements the weighted-average method using the entered completion percentages for ending WIP.
- Job overhead is calculated as direct labor hours multiplied by the hourly overhead rate, plus other overhead.
- The dashboard's total cost and profit cards summarize **job-order records**; process-cost totals are not included in those two cards.
- Records can be viewed and deleted, but there is no edit workflow, authentication, user/role management, or multi-user synchronization.
- The database is local SQLite storage and is not encrypted by the application. Protect the computer and database file, especially when records contain confidential business information.
- This is an educational/project application, not a certified accounting or ERP system. Validate calculations, policies, and local accounting requirements with a qualified accountant before relying on it for official reporting.
- The source file passed a Python syntax compilation check. Interactive GUI behavior and PDF printing have not been independently tested in every operating system.

- تمام مبالغ با واحد **تومان** نمایش داده می‌شوند. پیش از استفاده از اطلاعات واقعی کسب‌وکار، واحد پول و فرض‌های حسابداری را بررسی کنید.
- محاسبات هزینه‌یابی مرحله‌ای بر اساس روش میانگین موزون و درصدهای تکمیل واردشده برای موجودی پایان دوره انجام می‌شود.
- سربار سفارش کار از حاصل‌ضرب ساعات کار مستقیم در نرخ سربار ساعتی، به‌علاوه سایر سربار، محاسبه می‌شود.
- کارت‌های مجموع هزینه و سود داشبورد فقط سوابق **سفارش کار** را جمع می‌کنند؛ مجموع هزینه‌های مرحله‌ای در این دو کارت لحاظ نشده است.
- امکان مشاهده و حذف سوابق وجود دارد، اما ویرایش رکورد، احراز هویت، مدیریت نقش کاربران و همگام‌سازی چندکاربره پیاده‌سازی نشده است.
- پایگاه داده SQLite محلی است و برنامه اطلاعات آن را رمزنگاری نمی‌کند. در صورت وجود اطلاعات محرمانه تجاری، از رایانه و فایل پایگاه داده محافظت کنید.
- این پروژه آموزشی است و جایگزین نرم‌افزار حسابداری یا ERP تأییدشده نیست. پیش از استفاده برای گزارش رسمی، محاسبات و الزامات حسابداری محل فعالیت را با حسابدار متخصص بررسی کنید.
- فایل منبع از نظر نحوی با Python بررسی شده است؛ رفتار تعاملی رابط گرافیکی و چاپ PDF روی همه سیستم‌عامل‌ها به‌صورت مستقل آزمایش نشده است.

## Project structure | ساختار پروژه

```text
08_COSTPRO_Industrial_Cost_Accounting/
├── main.py
└── README.md
```

The SQLite database (`costpro.db`) is created automatically at runtime and is not included in the repository.

فایل پایگاه داده `costpro.db` هنگام اجرای برنامه به‌صورت خودکار ساخته می‌شود و در مخزن قرار نگرفته است.

## Learning outcomes | اهداف آموزشی

- Tkinter desktop application structure and themed widgets.
- SQLite schema design, parameterized inserts, queries, and deletion.
- Decimal-based financial calculations and input validation.
- Job-order costing and weighted-average process costing concepts.
- Equivalent-unit calculations and cost reconciliation.
- CSV generation, HTML report generation, and browser-based printing.

- طراحی برنامه دسکتاپ با Tkinter و ابزارهای گرافیکی.
- طراحی ساختار SQLite، درج پارامتری، پرس‌وجو و حذف داده‌ها.
- محاسبات مالی با Decimal و اعتبارسنجی ورودی.
- مفاهیم هزینه‌یابی سفارش کار و هزینه‌یابی مرحله‌ای به روش میانگین موزون.
- محاسبه واحدهای معادل و کنترل تخصیص هزینه.
- تولید CSV، ساخت گزارش HTML و چاپ از طریق مرورگر.

---
