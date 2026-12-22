<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:0F172A,55:1D4ED8,100:06B6D4&height=145&section=header&text=SKYBOUND%20%C2%B7%202D%20Platformer&fontSize=30&fontColor=FFFFFF&fontAlignY=52" width="100%" alt="SKYBOUND · 2D Platformer banner" />

  <img src="https://img.shields.io/badge/Python-Project-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python project" />
  <img src="https://img.shields.io/badge/Level-INTERMEDIATE-0891B2?style=flat-square" alt="INTERMEDIATE level" />
  <img src="https://img.shields.io/badge/Docs-English%20%2B%20Persian-7C3AED?style=flat-square" alt="Bilingual documentation" />

  <p><a href="../">← Repository home</a></p>

</div>

---

# SKYBOUND | بازی سکوبازی دوبعدی

## فارسی

### معرفی
SKYBOUND یک بازی سکوبازی دوبعدی (2D Platformer) با رابط گرافیکی Tkinter است. بازیکن باید در یک مسیر طولانی حرکت کند، از سکوها بپرد، سکه جمع کند، با دشمنان روبه‌رو شود و به خروجی مرحله برسد.

### امکانات
- حرکت افقی با کلیدهای A و D یا کلیدهای جهت‌دار
- پرش با Space، W یا کلید جهت بالا
- محیط پیمایش‌شونده با دوربین دنبال‌کننده بازیکن
- سکوهای متعدد و موانع محیطی
- جمع‌آوری سکه و افزایش امتیاز
- دشمنان متحرک و امکان حذف آن‌ها با فرود از بالا
- سیستم سه‌جان و آسیب‌پذیری موقت پس از برخورد
- افکت‌های ذرات و امتیازهای شناور
- نمایش امتیاز، تعداد سکه‌ها، جان‌ها و میزان پیشرفت
- توقف، صفحه شکست، صفحه پیروزی و شروع دوباره

### پیش‌نیازها
- Python 3
- Tkinter (معمولاً همراه نصب استاندارد Python ارائه می‌شود)
- بدون نیاز به کتابخانه‌های شخص ثالث

### اجرا
فایل `main.py` را در محیط Python اجرا کنید:

```bash
python main.py
```

### کنترل‌ها

| کلید | عملکرد |
|---|---|
| A / D یا ← / → | حرکت به چپ و راست |
| Space / W / ↑ | پرش |
| P | توقف یا ادامه |
| R | شروع مجدد پس از برد یا باخت |
| Esc | خروج |

### نکات و محدودیت‌های نسخه فعلی
- بازی در نسخه فعلی یک مرحله ثابت و از پیش طراحی‌شده دارد.
- متغیرهای مربوط به چندمرحله‌ای بودن و پرتابه‌ها در کد تعریف شده‌اند، اما سیستم مرحله‌بندی یا پرتابه قابل استفاده‌ای پیاده‌سازی نشده است.
- جان‌ها و امتیازها فقط در طول اجرای بازی نگهداری می‌شوند و ذخیره دائمی یا جدول رکورد وجود ندارد.
- کنترل‌ها صفحه‌کلیدمحور هستند و منوی تنظیمات یا انتخاب مرحله وجود ندارد.
- اجرای تعاملی و تست کامل گیم‌پلی در محیط‌های مختلف در این مستند تأیید نشده است.

### ساختار پروژه
- `main.py` — کد کامل بازی
- `README.md` — مستندات فارسی و انگلیسی

### اهداف آموزشی
تمرین برنامه‌نویسی شی‌گرا، رویدادهای Tkinter، حلقه بازی، زمان‌بندی فریم‌ها، حرکت و شتاب، برخورد مستطیلی، دوربین، مدیریت وضعیت بازی و ترسیم گرافیکی با Canvas.

---

## English

### Overview
SKYBOUND is a 2D platform game built with Python and Tkinter. The player travels through a long level, jumps across platforms, collects coins, encounters moving enemies, and reaches the exit.

### Features
- Horizontal movement with A/D or arrow keys
- Jumping with Space, W, or the Up arrow
- Scrolling world with a camera that follows the player
- Multiple platforms and a long level layout
- Coin collection and score tracking
- Moving enemies that can be defeated by landing on them
- Three-life system and temporary invulnerability after taking damage
- Particle effects and floating score indicators
- HUD showing score, coins, lives, and progress
- Pause, game-over, victory, and restart states

### Requirements
- Python 3
- Tkinter (normally included with standard Python installations)
- No third-party packages required

### Run
Run `main.py` with Python:

```bash
python main.py
```

### Controls

| Key | Action |
|---|---|
| A / D or ← / → | Move left and right |
| Space / W / ↑ | Jump |
| P | Pause or resume |
| R | Restart after winning or losing |
| Esc | Exit |

### Current Version Notes and Limitations
- The current version contains one predefined level.
- Variables for multiple levels and projectiles are declared, but a playable level progression or projectile mechanic is not implemented.
- Lives and scores are kept only during the current session; there is no persistent save system or high-score table.
- The game is keyboard-controlled and does not include a settings menu or level selector.
- Full interactive gameplay testing across different environments is not claimed in this documentation.

### Project Structure
- `main.py` — Complete game source code
- `README.md` — Persian and English documentation

### Learning Goals
Practice object-oriented programming, Tkinter events, game loops, frame timing, movement and acceleration, rectangle collision detection, camera scrolling, game-state management, and Canvas drawing.
