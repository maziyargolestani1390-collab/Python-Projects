import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import json
import os
import shutil
import time
import uuid
from datetime import datetime
APP_NAME = "KNOWLEDGE VAULT"
VERSION = "4.0 PRO"
DATA_FILE = "knowledge_vault.json"
BACKUP_FILE = "knowledge_vault_backup.json"
THEMES = [
    {
        "en": "Obsidian",
        "fa": "ابسیدین",
        "bg": "#080A0D",
        "panel": "#101419",
        "panel2": "#171D23",
        "input": "#0B0F13",
        "border": "#273039",
        "text": "#F5F7FA",
        "muted": "#89949E",
        "accent": "#4E8CFF",
        "accent2": "#326BCB",
        "danger": "#E25B68",
        "success": "#43C98A",
        "select": "#203B6C",
    },
    {
        "en": "Emerald",
        "fa": "زمردی",
        "bg": "#07100C",
        "panel": "#0E1914",
        "panel2": "#16251E",
        "input": "#09140F",
        "border": "#274034",
        "text": "#F1F8F4",
        "muted": "#8DA298",
        "accent": "#3BC582",
        "accent2": "#27975F",
        "danger": "#E3616D",
        "success": "#55D99A",
        "select": "#1B4A35",
    },
    {
        "en": "Ocean",
        "fa": "اقیانوسی",
        "bg": "#061015",
        "panel": "#0C1A21",
        "panel2": "#142932",
        "input": "#08151B",
        "border": "#24434D",
        "text": "#EFFAFF",
        "muted": "#8EAAB3",
        "accent": "#36BCD8",
        "accent2": "#278FA8",
        "danger": "#E46773",
        "success": "#49D0B0",
        "select": "#174E61",
    },
    {
        "en": "Royal",
        "fa": "سلطنتی",
        "bg": "#0F0917",
        "panel": "#181125",
        "panel2": "#251936",
        "input": "#120C1B",
        "border": "#3A294D",
        "text": "#FAF4FF",
        "muted": "#A99AB8",
        "accent": "#9D70EA",
        "accent2": "#754DBB",
        "danger": "#E66A83",
        "success": "#62D3A0",
        "select": "#49306C",
    },
    {
        "en": "Burgundy",
        "fa": "زرشکی",
        "bg": "#16090C",
        "panel": "#231014",
        "panel2": "#31171C",
        "input": "#190C0F",
        "border": "#47252C",
        "text": "#FFF3F5",
        "muted": "#B19A9F",
        "accent": "#D9586A",
        "accent2": "#A83E4E",
        "danger": "#F06C7B",
        "success": "#63D09C",
        "select": "#542A33",
    },
    {
        "en": "Champagne",
        "fa": "شامپاینی",
        "bg": "#141109",
        "panel": "#201C12",
        "panel2": "#2E2819",
        "input": "#18140C",
        "border": "#483E23",
        "text": "#FFF9E9",
        "muted": "#B3A987",
        "accent": "#D0AA52",
        "accent2": "#A78031",
        "danger": "#D76870",
        "success": "#78C78D",
        "select": "#55471F",
    },
    {
        "en": "Graphite",
        "fa": "گرافیتی",
        "bg": "#0E1012",
        "panel": "#181B1E",
        "panel2": "#24282C",
        "input": "#111417",
        "border": "#343A40",
        "text": "#F3F5F6",
        "muted": "#9AA3AA",
        "accent": "#AEB8C0",
        "accent2": "#808A92",
        "danger": "#DF6971",
        "success": "#72C99A",
        "select": "#3C474F",
    },
    {
        "en": "Pearl",
        "fa": "مرواریدی",
        "bg": "#E8EDF2",
        "panel": "#FFFFFF",
        "panel2": "#DDE4EB",
        "input": "#F5F7F9",
        "border": "#C9D2DA",
        "text": "#20252B",
        "muted": "#69747E",
        "accent": "#4774C9",
        "accent2": "#355AA2",
        "danger": "#C94C58",
        "success": "#31956A",
        "select": "#D3DFF5",
    },
]
DEFAULT_CATEGORIES = [
    ("General", "عمومی"),
    ("Computer Basics", "مبانی کامپیوتر"),
    ("Hardware", "سخت‌افزار"),
    ("Software", "نرم‌افزار"),
    ("Windows", "ویندوز"),
    ("Microsoft Word", "مایکروسافت ورد"),
    ("Microsoft Excel", "مایکروسافت اکسل"),
    ("Microsoft PowerPoint", "مایکروسافت پاورپوینت"),
    ("Internet", "اینترنت"),
    ("Networking", "شبکه"),
    ("Security", "امنیت"),
    ("ICDL", "ICDL"),
    ("Programming", "برنامه‌نویسی"),
    ("Other", "سایر"),
]
TEXT = {
    "en": {
        "brand": "KNOWLEDGE VAULT",
        "subtitle": "Your Personal Computer & ICDL Knowledge Base",
        "dashboard": "Dashboard",
        "all": "All Notes",
        "favorites": "Favorites",
        "recent": "Recent",
        "categories": "Categories",
        "your_notes": "YOUR KNOWLEDGE",
        "search": "SEARCH KNOWLEDGE",
        "search_hint": "Search title, content or category...",
        "new": "+  NEW NOTE",
        "language": "فارسی",
        "theme": "THEME",
        "settings": "Settings",
        "save": "Save",
        "saved": "All changes saved",
        "saving": "Saving...",
        "delete": "Delete",
        "favorite": "☆ Favorite",
        "favorite_on": "★ Favorite",
        "untitled": "Untitled Note",
        "new_knowledge": "New Knowledge",
        "title": "Note title",
        "content": "Start writing your knowledge here...",
        "category": "Category",
        "words": "Words",
        "characters": "Characters",
        "notes": "Notes",
        "created": "Created",
        "modified": "Modified",
        "backup": "Backup",
        "restore": "Restore",
        "import": "Import",
        "export": "Export",
        "manage": "Manage Categories",
        "next_theme": "Next Theme",
        "shortcuts": "Keyboard Shortcuts",
        "about": "About",
        "exit": "Exit",
        "file": "File",
        "tools": "Tools",
        "help": "Help",
        "font": "Text Size",
        "increase": "Increase Text",
        "decrease": "Decrease Text",
        "reset": "Reset Text Size",
        "duplicate": "Duplicate Note",
        "clear_search": "Clear Search",
        "welcome": "Welcome to your Knowledge Vault",
        "welcome_text": (
            "A beautiful personal knowledge base for everything "
            "you learn about computers, ICDL, Windows, Office, "
            "networking and programming."
        ),
        "quick_tip": "QUICK TIP",
        "tip_text": (
            "Use Ctrl+N to create a note, Ctrl+F to search, "
            "and Ctrl+S to save instantly."
        ),
        "no_note": "No note selected",
        "delete_title": "Delete Note",
        "delete_text": 'Delete "{0}"?\n\nThis action cannot be undone.',
        "delete_category": "Delete Category",
        "delete_category_text": 'Delete category "{0}"?',
        "new_category": "New Category",
        "category_name": "Category name:",
        "already_exists": "Already Exists",
        "already_text": "This category already exists.",
        "protected": "Protected",
        "protected_text": "The General category cannot be deleted.",
        "export_title": "Export Knowledge",
        "import_title": "Import Knowledge",
        "export_done": "Your knowledge was exported successfully.",
        "import_done": "{0} note(s) imported successfully.",
        "no_notes": "There are no notes to export.",
        "backup_done": "Backup created successfully.",
        "restore_done": "Backup restored successfully.",
        "backup_missing": "Backup file was not found.",
        "restore_warning": (
            "Restore the backup?\n\n"
            "Your current data will be replaced."
        ),
        "error": "Error",
        "about_text": (
            "KNOWLEDGE VAULT\n\n"
            "Personal Computer & ICDL Knowledge Base\n\n"
            "Version 4.0 PRO\n"
            "Python Standard Library only.\n"
            "No external packages required.\n\n"
            "Your knowledge stays locally on your computer."
        ),
        "shortcuts_text": (
            "Ctrl + N       New note\n"
            "Ctrl + S       Save\n"
            "Ctrl + F       Search\n"
            "Ctrl + D       Duplicate note\n"
            "Ctrl + +       Increase text\n"
            "Ctrl + -       Decrease text\n"
            "Ctrl + 0       Reset text\n"
            "Esc            Clear search\n"
            "Delete         Delete note"
        ),
    },

    "fa": {
        "brand": "گنجینهٔ دانش",
        "subtitle": "دفترچهٔ شخصی مفاهیم کامپیوتر و ICDL",
        "dashboard": "داشبورد",
        "all": "همهٔ یادداشت‌ها",
        "favorites": "موردعلاقه‌ها",
        "recent": "اخیر",
        "categories": "دسته‌بندی‌ها",
        "your_notes": "دانش شما",
        "search": "جستجوی دانش",
        "search_hint": "جستجو در عنوان، متن یا دسته‌بندی...",
        "new": "+  یادداشت جدید",
        "language": "English",
        "theme": "تم",
        "settings": "تنظیمات",
        "save": "ذخیره",
        "saved": "همهٔ تغییرات ذخیره شد",
        "saving": "در حال ذخیره...",
        "delete": "حذف",
        "favorite": "☆ موردعلاقه",
        "favorite_on": "★ موردعلاقه",
        "untitled": "یادداشت بدون عنوان",
        "new_knowledge": "دانش جدید",
        "title": "عنوان یادداشت",
        "content": "دانش خود را از اینجا بنویسید...",
        "category": "دسته‌بندی",
        "words": "کلمه",
        "characters": "کاراکتر",
        "notes": "یادداشت",
        "created": "ایجاد",
        "modified": "ویرایش",
        "backup": "نسخهٔ پشتیبان",
        "restore": "بازیابی",
        "import": "درون‌ریزی",
        "export": "برون‌بری",
        "manage": "مدیریت دسته‌بندی‌ها",
        "next_theme": "تغییر تم",
        "shortcuts": "میانبرهای صفحه‌کلید",
        "about": "دربارهٔ برنامه",
        "exit": "خروج",
        "file": "فایل",
        "tools": "ابزارها",
        "help": "راهنما",
        "font": "اندازهٔ متن",
        "increase": "بزرگ‌تر کردن متن",
        "decrease": "کوچک‌تر کردن متن",
        "reset": "بازگردانی اندازهٔ متن",
        "duplicate": "کپی از یادداشت",
        "clear_search": "پاک کردن جستجو",
        "welcome": "به گنجینهٔ دانش خوش آمدید",
        "welcome_text": (
            "دفترچهٔ شخصی شما برای نگهداری تمام چیزهایی که "
            "دربارهٔ کامپیوتر، ICDL، ویندوز، آفیس، شبکه و "
            "برنامه‌نویسی یاد می‌گیرید."
        ),
        "quick_tip": "نکتهٔ سریع",
        "tip_text": (
            "با Ctrl+N یادداشت جدید بسازید، با Ctrl+F جستجو "
            "کنید و با Ctrl+S فوراً ذخیره کنید."
        ),
        "no_note": "هیچ یادداشتی انتخاب نشده",
        "delete_title": "حذف یادداشت",
        "delete_text": 'آیا «{0}» حذف شود؟\n\nاین عملیات قابل بازگشت نیست.',
        "delete_category": "حذف دسته‌بندی",
        "delete_category_text": 'آیا دسته‌بندی «{0}» حذف شود؟',
        "new_category": "دسته‌بندی جدید",
        "category_name": "نام دسته‌بندی:",
        "already_exists": "از قبل وجود دارد",
        "already_text": "این دسته‌بندی از قبل وجود دارد.",
        "protected": "محافظت‌شده",
        "protected_text": "دسته‌بندی «عمومی» قابل حذف نیست.",
        "export_title": "برون‌بری دانش",
        "import_title": "درون‌ریزی دانش",
        "export_done": "دانش شما با موفقیت برون‌بری شد.",
        "import_done": "{0} یادداشت با موفقیت وارد شد.",
        "no_notes": "یادداشتی برای برون‌بری وجود ندارد.",
        "backup_done": "نسخهٔ پشتیبان با موفقیت ساخته شد.",
        "restore_done": "نسخهٔ پشتیبان با موفقیت بازیابی شد.",
        "backup_missing": "فایل نسخهٔ پشتیبان پیدا نشد.",
        "restore_warning": (
            "نسخهٔ پشتیبان بازیابی شود؟\n\n"
            "اطلاعات فعلی شما جایگزین خواهد شد."
        ),
        "error": "خطا",
        "about_text": (
            "گنجینهٔ دانش\n\n"
            "دفترچهٔ شخصی مفاهیم کامپیوتر و ICDL\n\n"
            "نسخهٔ 4.0 PRO\n"
            "فقط با کتابخانهٔ استاندارد Python.\n"
            "بدون نیاز به هیچ کتابخانهٔ خارجی.\n\n"
            "اطلاعات شما به‌صورت محلی روی رایانه باقی می‌ماند."
        ),
        "shortcuts_text": (
            "Ctrl + N       یادداشت جدید\n"
            "Ctrl + S       ذخیره\n"
            "Ctrl + F       جستجو\n"
            "Ctrl + D       کپی از یادداشت\n"
            "Ctrl + +       بزرگ‌تر کردن متن\n"
            "Ctrl + -       کوچک‌تر کردن متن\n"
            "Ctrl + 0       بازگردانی اندازهٔ متن\n"
            "Esc            پاک کردن جستجو\n"
            "Delete         حذف یادداشت"
        ),
    },
}
class KnowledgeVault:
    def __init__(self, root):
        self.root = root
        self.language = "en"
        self.theme_index = 0
        self.font_size = 11
        self.notes = []
        self.categories = list(DEFAULT_CATEGORIES)
        self.current_id = None
        self.filtered_notes = []
        self.filter_mode = "all"
        self.loading = False
        self.dirty = False
        self.save_job = None
        self.clock_job = None
        self.animation_job = None
        self.load_data()
        self.normalize_data()
        self.setup_window()
        self.create_styles()
        self.build_ui()
        self.create_menu()
        self.apply_theme()
        self.update_language()
        self.refresh_categories()
        self.refresh_notes()
        self.update_dashboard_stats()
        self.start_clock()
        self.animate_intro()
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.on_close
        )
    def t(self, key):
        return TEXT[self.language].get(
            key,
            key
        )
    def theme(self):
        return THEMES[self.theme_index]

    def now(self):
        return datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    def short_now(self):
        return datetime.now().strftime(
            "%Y-%m-%d %H:%M"
        )
    def category_display(self, key):
        for en, fa in self.categories:
            if key == en:
                return fa if self.language == "fa" else en
        return key
    def category_key(self, display):
        for en, fa in self.categories:
            if display == en or display == fa:
                return en
        return "General"
    def setup_window(self):
        self.root.title(
            f"{APP_NAME} • {VERSION}"
        )
        self.root.geometry(
            "1380x850"
        )
        self.root.minsize(
            1050,
            680
        )

        self.root.configure(
            bg=self.theme()["bg"]
        )
        try:
            self.root.state("zoomed")
        except tk.TclError:
            pass
    def load_data(self):
        if not os.path.exists(DATA_FILE):
            return
        try:
            with open(
                DATA_FILE,
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            if not isinstance(data, dict):
                return
            self.notes = data.get(
                "notes",
                []
            )
            saved_categories = data.get(
                "categories"
            )
            if isinstance(
                saved_categories,
                list
            ):
                clean = []
                for item in saved_categories:
                    if (
                        isinstance(item, list)
                        and len(item) == 2
                    ):
                        clean.append(
                            tuple(item)
                        )
                if clean:
                    self.categories = clean
            lang = data.get(
                "language",
                "en"
            )
            if lang in ("en", "fa"):
                self.language = lang
            theme = data.get(
                "theme",
                0
            )
            if isinstance(theme, int):
                self.theme_index = (
                    theme % len(THEMES)
                )
            size = data.get(
                "font_size",
                11
            )
            if isinstance(size, int):
                self.font_size = max(
                    9,
                    min(24, size)
                )
        except (
            OSError,
            ValueError,
            TypeError,
            json.JSONDecodeError
        ):
            self.notes = []
    def normalize_data(self):
        if not isinstance(self.notes, list):
            self.notes = []
        clean = []
        for note in self.notes:
            if not isinstance(note, dict):
                continue
            item = dict(note)
            if not item.get("id"):
                item["id"] = uuid.uuid4().hex
            item["title"] = str(
                item.get("title", "")
            )
            item["content"] = str(
                item.get("content", "")
            )
            category = item.get(
                "category",
                "General"
            )
            if not isinstance(category, str):
                category = "General"
            known = {
                en
                for en, _ in self.categories
            }
            if category not in known:
                category = "General"
            item["category"] = category
            item["favorite"] = bool(
                item.get("favorite", False)
            )
            item["created"] = str(
                item.get(
                    "created",
                    self.short_now()
                )
            )
            item["modified"] = str(
                item.get(
                    "modified",
                    self.short_now()
                )
            )
            clean.append(item)
        self.notes = clean
    def save_data(self, silent=False):
        data = {
            "version": VERSION,
            "notes": self.notes,
            "categories": [
                list(x)
                for x in self.categories
            ],
            "language": self.language,
            "theme": self.theme_index,
            "font_size": self.font_size,
        }
        temp = DATA_FILE + ".tmp"
        try:
            with open(
                temp,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=2
                )
            os.replace(
                temp,
                DATA_FILE
            )
            self.dirty = False
            if not silent and hasattr(
                self,
                "status_label"
            ):
                self.status_label.configure(
                    text=self.t("saved")
                )
        except OSError as error:
            try:
                if os.path.exists(temp):
                    os.remove(temp)
            except OSError:
                pass
            if not silent:
                messagebox.showerror(
                    self.t("error"),
                    str(error)
                )
    def schedule_save(self):
        self.dirty = True

        if self.save_job:
            try:
                self.root.after_cancel(
                    self.save_job
                )
            except tk.TclError:
                pass
        self.save_job = self.root.after(
            650,
            lambda: self.save_data(
                silent=True
            )
        )
        if hasattr(
            self,
            "status_label"
        ):
            self.status_label.configure(
                text=self.t("saving")
            )
    def create_styles(self):
        self.style = ttk.Style()
        try:
            self.style.theme_use(
                "clam"
            )
        except tk.TclError:
            pass
    def configure_ttk(self):
        c = self.theme()
        self.style.configure(
            "Vault.TCombobox",
            fieldbackground=c["input"],
            background=c["panel2"],
            foreground=c["text"],
            bordercolor=c["border"],
            arrowcolor=c["accent"],
            padding=7
        )
        self.style.map(
            "Vault.TCombobox",
            fieldbackground=[
                ("readonly", c["input"])
            ],
            foreground=[
                ("readonly", c["text"])
            ]
        )

        self.style.configure(
            "Vault.Vertical.TScrollbar",
            background=c["panel2"],
            troughcolor=c["input"],
            bordercolor=c["input"],
            arrowcolor=c["muted"],
            width=10
        )
    def build_ui(self):
        c = self.theme()
        self.header = tk.Frame(
            self.root,
            height=82
        )
        self.header.pack(
            fill="x",
            side="top"
        )
        self.header.pack_propagate(False)
        self.brand_frame = tk.Frame(
            self.header
        )
        self.brand_frame.pack(
            side="left",
            padx=26
        )
        self.brand = tk.Label(
            self.brand_frame,
            font=(
                "Segoe UI",
                18,
                "bold"
            )
        )
        self.brand.pack(
            anchor="w",
            pady=(12, 0)
        )
        self.subtitle = tk.Label(
            self.brand_frame,
            font=(
                "Segoe UI",
                9
            )
        )
        self.subtitle.pack(
            anchor="w"
        )
        self.header_buttons = tk.Frame(
            self.header
        )
        self.header_buttons.pack(
            side="right",
            padx=20
        )
        self.new_button = self.make_button(
            self.header_buttons,
            command=self.new_note,
            accent=True,
            width=18
        )
        self.new_button.pack(
            side="right",
            padx=4,
            pady=18,
            ipady=7
        )

        self.language_button = self.make_button(
            self.header_buttons,
            command=self.toggle_language,
            width=12
        )
        self.language_button.pack(
            side="right",
            padx=4,
            pady=18,
            ipady=7
        )

        self.theme_button = self.make_button(
            self.header_buttons,
            command=self.next_theme,
            width=16
        )
        self.theme_button.pack(
            side="right",
            padx=4,
            pady=18,
            ipady=7
        )
        self.body = tk.Frame(
            self.root
        )
        self.body.pack(
            fill="both",
            expand=True,
            padx=14,
            pady=(0, 14)
        )
        self.sidebar = tk.Frame(
            self.body,
            width=300
        )
        self.sidebar.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )
        self.sidebar.pack_propagate(False)
        self.search_area = tk.Frame(
            self.sidebar
        )
        self.search_area.pack(
            fill="x",
            padx=14,
            pady=(16, 8)
        )
        self.search_label = tk.Label(
            self.search_area,
            font=(
                "Segoe UI",
                8,
                "bold"
            )
        )
        self.search_label.pack(
            anchor="w",
            pady=(0, 6)
        )
        self.search_var = tk.StringVar()

        self.search_entry = tk.Entry(
            self.search_area,
            textvariable=self.search_var,
            relief="flat",
            bd=0,
            font=(
                "Segoe UI",
                10
            )
        )
        self.search_entry.pack(
            fill="x",
            ipady=10
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda e: self.refresh_notes()
        )

        self.category_filter_var = tk.StringVar()

        self.category_filter = ttk.Combobox(
            self.search_area,
            textvariable=self.category_filter_var,
            state="readonly",
            style="Vault.TCombobox",
            font=(
                "Segoe UI",
                9
            )
        )
        self.category_filter.pack(
            fill="x",
            pady=(8, 0)
        )

        self.category_filter.bind(
            "<<ComboboxSelected>>",
            lambda e: self.refresh_notes()
        )

        # Navigation

        self.navigation = tk.Frame(
            self.sidebar
        )
        self.navigation.pack(
            fill="x",
            padx=10,
            pady=(5, 5)
        )

        self.nav_buttons = {}

        for key, symbol in (
            ("dashboard", "⌂"),
            ("all", "▤"),
            ("favorites", "★"),
            ("recent", "◷"),
        ):

            button = self.make_button(
                self.navigation,
                command=lambda k=key:
                self.navigate(k),
                width=28
            )

            button.pack(
                fill="x",
                pady=2,
                ipady=7
            )

            self.nav_buttons[key] = (
                button,
                symbol
            )
        self.notes_heading = tk.Frame(
            self.sidebar
        )
        self.notes_heading.pack(
            fill="x",
            padx=16,
            pady=(14, 5)
        )

        self.notes_title = tk.Label(
            self.notes_heading,
            font=(
                "Segoe UI",
                8,
                "bold"
            )
        )
        self.notes_title.pack(
            side="left"
        )

        self.note_count = tk.Label(
            self.notes_heading,
            font=(
                "Segoe UI",
                8,
                "bold"
            )
        )
        self.note_count.pack(
            side="right"
        )

        self.list_frame = tk.Frame(
            self.sidebar
        )
        self.list_frame.pack(
            fill="both",
            expand=True,
            padx=13,
            pady=(0, 10)
        )

        self.note_list = tk.Listbox(
            self.list_frame,
            relief="flat",
            bd=0,
            highlightthickness=0,
            activestyle="none",
            font=(
                "Segoe UI",
                10
            ),
            selectborderwidth=0
        )
        self.note_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.note_scroll = ttk.Scrollbar(
            self.list_frame,
            orient="vertical",
            command=self.note_list.yview,
            style="Vault.Vertical.TScrollbar"
        )
        self.note_scroll.pack(
            side="right",
            fill="y"
        )

        self.note_list.configure(
            yscrollcommand=self.note_scroll.set
        )

        self.note_list.bind(
            "<<ListboxSelect>>",
            self.select_note
        )

        self.note_list.bind(
            "<Double-Button-1>",
            lambda e: self.focus_editor()
        )

        self.sidebar_actions = tk.Frame(
            self.sidebar
        )
        self.sidebar_actions.pack(
            fill="x",
            padx=13,
            pady=(0, 13)
        )

        self.manage_button = self.make_button(
            self.sidebar_actions,
            command=self.manage_categories
        )
        self.manage_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 4),
            ipady=7
        )

        self.backup_button = self.make_button(
            self.sidebar_actions,
            command=self.create_backup
        )
        self.backup_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(4, 0),
            ipady=7
        )

        self.editor_panel = tk.Frame(
            self.body
        )
        self.editor_panel.pack(
            side="left",
            fill="both",
            expand=True
        )
        self.editor_top = tk.Frame(
            self.editor_panel,
            height=74
        )
        self.editor_top.pack(
            fill="x",
            padx=20,
            pady=(15, 5)
        )
        self.editor_top.pack_propagate(False)

        self.title_var = tk.StringVar()

        self.title_entry = tk.Entry(
            self.editor_top,
            textvariable=self.title_var,
            relief="flat",
            bd=0,
            font=(
                "Segoe UI",
                22,
                "bold"
            )
        )
        self.title_entry.pack(
            side="left",
            fill="x",
            expand=True
        )

        self.title_entry.bind(
            "<KeyRelease>",
            lambda e: self.on_editor_change()
        )

        self.category_var = tk.StringVar()

        self.category_combo = ttk.Combobox(
            self.editor_top,
            textvariable=self.category_var,
            state="readonly",
            width=21,
            style="Vault.TCombobox",
            font=(
                "Segoe UI",
                9
            )
        )
        self.category_combo.pack(
            side="right",
            padx=(12, 0)
        )

        self.category_combo.bind(
            "<<ComboboxSelected>>",
            lambda e: self.on_category_changed()
        )
        self.toolbar = tk.Frame(
            self.editor_panel,
            height=44
        )
        self.toolbar.pack(
            fill="x",
            padx=20
        )
        self.toolbar.pack_propagate(False)

        self.favorite_button = self.make_button(
            self.toolbar,
            command=self.toggle_favorite
        )
        self.favorite_button.pack(
            side="left",
            padx=(0, 4),
            ipady=5,
            ipadx=7
        )

        self.duplicate_button = self.make_button(
            self.toolbar,
            command=self.duplicate_note
        )
        self.duplicate_button.pack(
            side="left",
            padx=4,
            ipady=5,
            ipadx=7
        )

        self.delete_button = self.make_button(
            self.toolbar,
            command=self.delete_note,
            danger=True
        )
        self.delete_button.pack(
            side="left",
            padx=4,
            ipady=5,
            ipadx=7
        )

        self.zoom_label = tk.Label(
            self.toolbar,
            font=(
                "Segoe UI",
                8,
                "bold"
            )
        )
        self.zoom_label.pack(
            side="right",
            padx=7
        )

        self.zoom_out = self.make_button(
            self.toolbar,
            command=self.zoom_down,
            width=4
        )
        self.zoom_out.pack(
            side="right",
            padx=2,
            ipady=4
        )

        self.zoom_in = self.make_button(
            self.toolbar,
            command=self.zoom_up,
            width=4
        )
        self.zoom_in.pack(
            side="right",
            padx=2,
            ipady=4
        )
        self.editor_frame = tk.Frame(
            self.editor_panel
        )
        self.editor_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(4, 7)
        )

        self.content_text = tk.Text(
            self.editor_frame,
            wrap="word",
            undo=True,
            relief="flat",
            bd=0,
            padx=25,
            pady=23,
            font=(
                "Segoe UI",
                self.font_size
            ),
            insertwidth=2
        )
        self.content_text.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.content_scroll = ttk.Scrollbar(
            self.editor_frame,
            orient="vertical",
            command=self.content_text.yview,
            style="Vault.Vertical.TScrollbar"
        )
        self.content_scroll.pack(
            side="right",
            fill="y"
        )

        self.content_text.configure(
            yscrollcommand=self.content_scroll.set
        )

        self.content_text.bind(
            "<KeyRelease>",
            lambda e: self.on_editor_change()
        )
        self.bottom = tk.Frame(
            self.editor_panel,
            height=38
        )
        self.bottom.pack(
            fill="x",
            padx=20
        )
        self.bottom.pack_propagate(False)

        self.status_label = tk.Label(
            self.bottom,
            font=(
                "Segoe UI",
                8
            )
        )
        self.status_label.pack(
            side="left"
        )

        self.stats_label = tk.Label(
            self.bottom,
            font=(
                "Segoe UI",
                8
            )
        )
        self.stats_label.pack(
            side="right"
        )
        self.root.bind(
            "<Control-n>",
            lambda e: self.new_note()
        )

        self.root.bind(
            "<Control-s>",
            lambda e: self.manual_save()
        )

        self.root.bind(
            "<Control-f>",
            lambda e: self.focus_search()
        )

        self.root.bind(
            "<Control-d>",
            lambda e: self.duplicate_note()
        )

        self.root.bind(
            "<Control-plus>",
            lambda e: self.zoom_up()
        )

        self.root.bind(
            "<Control-equal>",
            lambda e: self.zoom_up()
        )

        self.root.bind(
            "<Control-minus>",
            lambda e: self.zoom_down()
        )

        self.root.bind(
            "<Control-0>",
            lambda e: self.reset_zoom()
        )

        self.root.bind(
            "<Escape>",
            lambda e: self.clear_search()
        )

        self.root.bind(
            "<Delete>",
            lambda e: self.delete_note()
        )
    def make_button(
        self,
        parent,
        command=None,
        accent=False,
        danger=False,
        width=None
    ):
        button = tk.Button(
            parent,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=command,
            font=(
                "Segoe UI",
                9,
                "bold"
            )
        )

        if width:
            button.configure(
                width=width
            )
        button.bind(
            "<Enter>",
            self.button_enter
        )

        button.bind(
            "<Leave>",
            self.button_leave
        )

        button._vault_accent = accent
        button._vault_danger = danger

        return button

    def button_enter(self, event):
        button = event.widget
        c = self.theme()

        if getattr(
            button,
            "_vault_accent",
            False
        ):
            button.configure(
                bg=c["accent2"]
            )
        elif getattr(
            button,
            "_vault_danger",
            False
        ):
            button.configure(
                bg=c["danger"],
                fg="#FFFFFF"
            )
        else:
            button.configure(
                bg=c["border"]
            )

    def button_leave(self, event):
        self.apply_button_color(
            event.widget
        )

    def apply_button_color(self, button):
        c = self.theme()

        if getattr(
            button,
            "_vault_accent",
            False
        ):
            button.configure(
                bg=c["accent"],
                fg="#FFFFFF",
                activebackground=c["accent2"],
                activeforeground="#FFFFFF"
            )
        elif getattr(
            button,
            "_vault_danger",
            False
        ):
            button.configure(
                bg=c["panel2"],
                fg=c["danger"],
                activebackground=c["danger"],
                activeforeground="#FFFFFF"
            )
        else:
            button.configure(
                bg=c["panel2"],
                fg=c["text"],
                activebackground=c["accent2"],
                activeforeground="#FFFFFF"
            )
    def apply_theme(self):

        c = self.theme()

        self.root.configure(
            bg=c["bg"]
        )

        panels = [
            self.header,
            self.brand_frame,
            self.body,
            self.sidebar,
            self.search_area,
            self.navigation,
            self.notes_heading,
            self.list_frame,
            self.sidebar_actions,
            self.editor_panel,
            self.editor_top,
            self.toolbar,
            self.editor_frame,
            self.bottom,
            self.header_buttons,
        ]

        for widget in panels:
            widget.configure(
                bg=c["panel"]
            )

        self.search_entry.configure(
            bg=c["input"],
            fg=c["text"],
            insertbackground=c["text"]
        )

        self.title_entry.configure(
            bg=c["panel"],
            fg=c["text"],
            insertbackground=c["text"]
        )

        self.content_text.configure(
            bg=c["input"],
            fg=c["text"],
            insertbackground=c["text"],
            selectbackground=c["select"],
            selectforeground=c["text"]
        )

        self.note_list.configure(
            bg=c["input"],
            fg=c["text"],
            selectbackground=c["select"],
            selectforeground=c["text"]
        )

        self.brand.configure(
            bg=c["panel"],
            fg=c["text"]
        )

        self.subtitle.configure(
            bg=c["panel"],
            fg=c["muted"]
        )

        self.search_label.configure(
            bg=c["panel"],
            fg=c["muted"]
        )

        self.notes_title.configure(
            bg=c["panel"],
            fg=c["muted"]
        )

        self.note_count.configure(
            bg=c["panel"],
            fg=c["accent"]
        )

        self.status_label.configure(
            bg=c["panel"],
            fg=c["muted"]
        )

        self.stats_label.configure(
            bg=c["panel"],
            fg=c["muted"]
        )

        self.zoom_label.configure(
            bg=c["panel"],
            fg=c["muted"]
        )

        for button in (
            self.new_button,
            self.language_button,
            self.theme_button,
            self.manage_button,
            self.backup_button,
            self.favorite_button,
            self.duplicate_button,
            self.delete_button,
            self.zoom_in,
            self.zoom_out,
        ):
            self.apply_button_color(
                button
            )

        self.configure_ttk()

        self.update_favorite_button()
        self.configure_direction()
    def toggle_language(self):

        self.language = (
            "fa"
            if self.language == "en"
            else "en"
        )

        self.update_language()
        self.refresh_categories()
        self.refresh_notes()
        self.update_dashboard_stats()
        self.schedule_save()

    def update_language(self):

        c = self.theme()

        self.brand.configure(
            text=self.t("brand")
        )

        self.subtitle.configure(
            text=self.t("subtitle")
        )

        self.search_label.configure(
            text=self.t("search")
        )

        self.notes_title.configure(
            text=self.t("your_notes")
        )

        self.new_button.configure(
            text=self.t("new")
        )

        self.language_button.configure(
            text="文  " + self.t("language")
        )

        theme_name = (
            c["name_fa"]
            if "name_fa" in c
            else (
                THEMES[
                    self.theme_index
                ]["fa"]
                if "fa" in THEMES[
                    self.theme_index
                ]
                else ""
            )
        )

        theme_data = THEMES[
            self.theme_index
        ]

        self.theme_button.configure(
            text=(
                "◐  "
                + (
                    theme_data["fa"]
                    if self.language == "fa"
                    else theme_data["en"]
                )
            )
        )

        self.manage_button.configure(
            text="⚙  " + self.t("manage")
        )

        self.backup_button.configure(
            text="◈  " + self.t("backup")
        )

        self.favorite_button.configure(
            text=self.t("favorite")
        )

        self.duplicate_button.configure(
            text="⧉  " + self.t("duplicate")
        )

        self.delete_button.configure(
            text="✕  " + self.t("delete")
        )

        self.zoom_label.configure(
            text=f"{self.font_size}px"
        )

        self.search_entry.configure(
            justify=(
                "right"
                if self.language == "fa"
                else "left"
            )
        )

        self.update_nav_labels()
        self.update_menu_language()
        self.configure_direction()

    def update_nav_labels(self):

        labels = {
            "dashboard": self.t("dashboard"),
            "all": self.t("all"),
            "favorites": self.t("favorites"),
            "recent": self.t("recent"),
        }

        for key, (
            button,
            symbol
        ) in self.nav_buttons.items():

            button.configure(
                text=f"   {symbol}   {labels[key]}"
            )

    def configure_direction(self):

        rtl = self.language == "fa"

        self.title_entry.configure(
            justify="right" if rtl else "left"
        )

        self.search_entry.configure(
            justify="right" if rtl else "left"
        )

        self.content_text.tag_configure(
            "direction",
            justify="right" if rtl else "left"
        )

        self.content_text.tag_add(
            "direction",
            "1.0",
            "end"
        )

        try:
            self.note_list.configure(
                justify="right" if rtl else "left"
            )
        except tk.TclError:
            pass
    def refresh_categories(self):

        values = [self.t("all")]

        for en, fa in self.categories:
            values.append(
                fa
                if self.language == "fa"
                else en
            )

        self.category_filter["values"] = values

        current = (
            self.category_filter_var.get()
        )

        if current not in values:
            self.category_filter_var.set(
                self.t("all")
            )

        editor_values = [
            fa
            if self.language == "fa"
            else en
            for en, fa in self.categories
        ]

        self.category_combo["values"] = (
            editor_values
        )

        note = self.get_current_note()

        if note:
            self.category_var.set(
                self.category_display(
                    note.get(
                        "category",
                        "General"
                    )
                )
            )
        elif editor_values:
            self.category_var.set(
                editor_values[0]
            )

    def manage_categories(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            self.t("manage")
        )

        window.geometry(
            "500x580"
        )

        window.minsize(
            420,
            480
        )

        window.transient(
            self.root
        )

        window.grab_set()

        c = self.theme()

        window.configure(
            bg=c["bg"]
        )

        heading = tk.Label(
            window,
            text=self.t("manage").upper(),
            bg=c["bg"],
            fg=c["text"],
            font=(
                "Segoe UI",
                15,
                "bold"
            )
        )
        heading.pack(
            anchor="w",
            padx=24,
            pady=(24, 10)
        )

        listbox = tk.Listbox(
            window,
            bg=c["input"],
            fg=c["text"],
            selectbackground=c["select"],
            selectforeground=c["text"],
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=(
                "Segoe UI",
                10
            )
        )
        listbox.pack(
            fill="both",
            expand=True,
            padx=24,
            pady=10
        )

        def refresh():

            listbox.delete(
                0,
                tk.END
            )

            for en, fa in self.categories:
                listbox.insert(
                    tk.END,
                    fa
                    if self.language == "fa"
                    else en
                )

        def add():

            name = simpledialog.askstring(
                self.t("new_category"),
                self.t("category_name"),
                parent=window
            )

            if not name:
                return

            name = name.strip()

            if not name:
                return

            for en, fa in self.categories:

                if name.lower() in (
                    en.lower(),
                    fa.lower()
                ):

                    messagebox.showwarning(
                        self.t("already_exists"),
                        self.t("already_text"),
                        parent=window
                    )
                    return

            self.categories.append(
                (
                    name,
                    name
                )
            )

            refresh()
            self.refresh_categories()
            self.schedule_save()

        def remove():

            selected = listbox.curselection()

            if not selected:
                return

            index = selected[0]

            if index == 0:

                messagebox.showwarning(
                    self.t("protected"),
                    self.t("protected_text"),
                    parent=window
                )
                return

            category = self.categories[
                index
            ][0]

            if not messagebox.askyesno(
                self.t("delete_category"),
                self.t(
                    "delete_category_text"
                ).format(
                    self.category_display(
                        category
                    )
                ),
                parent=window
            ):
                return

            for note in self.notes:
                if note.get(
                    "category"
                ) == category:
                    note["category"] = "General"

            del self.categories[
                index
            ]

            refresh()
            self.refresh_categories()
            self.refresh_notes()
            self.schedule_save()

        actions = tk.Frame(
            window,
            bg=c["bg"]
        )
        actions.pack(
            fill="x",
            padx=24,
            pady=(5, 24)
        )

        add_button = tk.Button(
            actions,
            text="+  " + self.t("new_category"),
            command=add,
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=c["accent"],
            fg="#FFFFFF",
            activebackground=c["accent2"],
            activeforeground="#FFFFFF",
            font=(
                "Segoe UI",
                9,
                "bold"
            )
        )
        add_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 5),
            ipady=8
        )

        remove_button = tk.Button(
            actions,
            text="✕  " + self.t("delete"),
            command=remove,
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=c["panel2"],
            fg=c["danger"],
            activebackground=c["danger"],
            activeforeground="#FFFFFF",
            font=(
                "Segoe UI",
                9,
                "bold"
            )
        )
        remove_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(5, 0),
            ipady=8
        )

        refresh()
    def refresh_notes(self):

        search = (
            self.search_var
            .get()
            .strip()
            .lower()
        )

        selected = (
            self.category_filter_var
            .get()
        )

        self.filtered_notes = []

        for note in self.notes:

            category = note.get(
                "category",
                "General"
            )

            display_category = (
                self.category_display(
                    category
                )
            )

            if (
                selected
                and selected != self.t("all")
                and selected != display_category
            ):
                continue

            if (
                self.filter_mode
                == "favorites"
                and not note.get(
                    "favorite",
                    False
                )
            ):
                continue

            searchable = (
                note.get("title", "")
                + " "
                + note.get("content", "")
                + " "
                + category
                + " "
                + display_category
            ).lower()

            if search and search not in searchable:
                continue

            self.filtered_notes.append(
                note
            )

        if self.filter_mode == "recent":

            self.filtered_notes.sort(
                key=lambda n:
                n.get(
                    "modified",
                    ""
                ),
                reverse=True
            )

        else:

            self.filtered_notes.sort(
                key=lambda n: (
                    n.get(
                        "favorite",
                        False
                    ),
                    n.get(
                        "modified",
                        ""
                    )
                ),
                reverse=True
            )

        self.note_list.delete(
            0,
            tk.END
        )

        for note in self.filtered_notes:

            title = (
                note.get(
                    "title",
                    ""
                ).strip()
                or self.t("untitled")
            )

            if note.get(
                "favorite",
                False
            ):
                title = "★  " + title

            self.note_list.insert(
                tk.END,
                title
            )

        self.note_count.configure(
            text=str(
                len(
                    self.filtered_notes
                )
            )
        )

        self.select_current_in_list()
        self.update_dashboard_stats()

    def select_current_in_list(self):

        if not self.current_id:
            return

        for index, note in enumerate(
            self.filtered_notes
        ):

            if note.get(
                "id"
            ) == self.current_id:

                self.note_list.selection_clear(
                    0,
                    tk.END
                )

                self.note_list.selection_set(
                    index
                )

                self.note_list.see(
                    index
                )

                break

    def select_note(self, event=None):

        selected = (
            self.note_list.curselection()
        )

        if not selected:
            return

        index = selected[0]

        if index >= len(
            self.filtered_notes
        ):
            return

        self.load_note(
            self.filtered_notes[index]
        )

    def navigate(self, mode):

        self.filter_mode = mode

        if mode == "dashboard":
            self.show_dashboard()
            return

        self.refresh_notes()
    def new_note(self):

        now = self.short_now()

        note = {
            "id": uuid.uuid4().hex,
            "title": self.t("new_knowledge"),
            "content": "",
            "category": "General",
            "favorite": False,
            "created": now,
            "modified": now,
        }

        self.notes.append(
            note
        )

        self.current_id = note["id"]
        self.filter_mode = "all"

        self.refresh_notes()
        self.load_note(note)

        self.title_entry.focus_set()
        self.title_entry.select_range(
            0,
            tk.END
        )

        self.animate_focus(
            self.title_entry
        )

        self.schedule_save()

    def load_note(self, note):

        self.loading = True

        self.current_id = note.get(
            "id"
        )

        self.title_var.set(
            note.get(
                "title",
                ""
            )
        )

        self.category_var.set(
            self.category_display(
                note.get(
                    "category",
                    "General"
                )
            )
        )

        self.content_text.delete(
            "1.0",
            tk.END
        )

        self.content_text.insert(
            "1.0",
            note.get(
                "content",
                ""
            )
        )

        self.configure_direction()
        self.update_favorite_button()
        self.update_editor_stats()

        self.status_label.configure(
            text=(
                self.t("modified")
                + ": "
                + note.get(
                    "modified",
                    ""
                )
            )
        )

        self.loading = False

    def get_current_note(self):

        if not self.current_id:
            return None

        for note in self.notes:
            if note.get(
                "id"
            ) == self.current_id:
                return note

        return None

    def on_editor_change(self):

        if self.loading:
            return

        note = self.get_current_note()

        if not note:
            return

        note["title"] = (
            self.title_var
            .get()
            .strip()
        )

        note["content"] = (
            self.content_text.get(
                "1.0",
                "end-1c"
            )
        )

        note["category"] = (
            self.category_key(
                self.category_var.get()
            )
        )

        note["modified"] = self.short_now()

        self.update_editor_stats()
        self.refresh_notes()
        self.schedule_save()

    def on_category_changed(self):

        if self.loading:
            return

        note = self.get_current_note()

        if not note:
            return

        note["category"] = (
            self.category_key(
                self.category_var.get()
            )
        )

        note["modified"] = self.short_now()

        self.refresh_notes()
        self.schedule_save()

    def toggle_favorite(self):

        note = self.get_current_note()

        if not note:
            return

        note["favorite"] = not note.get(
            "favorite",
            False
        )

        note["modified"] = self.short_now()

        self.update_favorite_button()
        self.refresh_notes()
        self.schedule_save()

    def update_favorite_button(self):

        if not hasattr(
            self,
            "favorite_button"
        ):
            return

        c = self.theme()
        note = self.get_current_note()

        if note and note.get(
            "favorite",
            False
        ):

            self.favorite_button.configure(
                text=self.t("favorite_on"),
                bg=c["accent"],
                fg="#FFFFFF",
                activebackground=c["accent2"],
                activeforeground="#FFFFFF"
            )

        else:

            self.favorite_button.configure(
                text=self.t("favorite"),
                bg=c["panel2"],
                fg=c["accent"],
                activebackground=c["accent"],
                activeforeground="#FFFFFF"
            )

    def duplicate_note(self):

        note = self.get_current_note()

        if not note:
            return

        new_note = dict(note)

        new_note["id"] = uuid.uuid4().hex

        original_title = (
            note.get(
                "title",
                self.t("untitled")
            )
            or self.t("untitled")
        )

        new_note["title"] = (
            original_title
            + (
                " — Copy"
                if self.language == "en"
                else " — کپی"
            )
        )

        new_note["created"] = self.short_now()
        new_note["modified"] = self.short_now()
        new_note["favorite"] = False

        self.notes.append(
            new_note
        )

        self.current_id = new_note["id"]

        self.refresh_notes()
        self.load_note(new_note)

        self.schedule_save()

    def delete_note(self):

        note = self.get_current_note()

        if not note:
            return

        title = (
            note.get(
                "title",
                ""
            )
            or self.t("untitled")
        )

        if not messagebox.askyesno(
            self.t("delete_title"),
            self.t(
                "delete_text"
            ).format(title)
        ):
            return

        self.notes = [
            n
            for n in self.notes
            if n.get(
                "id"
            ) != self.current_id
        ]

        self.current_id = None

        self.title_var.set("")
        self.content_text.delete(
            "1.0",
            tk.END
        )

        self.refresh_notes()
        self.update_favorite_button()
        self.update_editor_stats()

        self.status_label.configure(
            text=self.t("saved")
        )

        self.schedule_save()
    def show_dashboard(self):
        self.current_id = None
        self.title_var.set(
            self.t("welcome")
        )
        self.category_var.set(
            self.category_display(
                "General"
            )
        )

        total = len(
            self.notes
        )

        favorites = sum(
            1
            for n in self.notes
            if n.get(
                "favorite",
                False
            )
        )

        words = sum(
            len(
                n.get(
                    "content",
                    ""
                ).split()
            )
            for n in self.notes
        )

        categories = len(
            self.categories
        )

        dashboard = (
            self.t("welcome")
            + "\n\n"
            + self.t("welcome_text")
            + "\n\n"
            + "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            + (
                "▣  "
                + self.t("notes")
                + ": "
                + str(total)
                + "\n\n"
            )
            + (
                "★  "
                + self.t("favorites")
                + ": "
                + str(favorites)
                + "\n\n"
            )
            + (
                "Aa  "
                + self.t("words")
                + ": "
                + str(words)
                + "\n\n"
            )
            + (
                "◈  "
                + self.t("categories")
                + ": "
                + str(categories)
                + "\n\n"
            )
            + "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            + self.t("quick_tip")
            + "\n\n"
            + self.t("tip_text")
        )

        self.content_text.delete(
            "1.0",
            tk.END
        )

        self.content_text.insert(
            "1.0",
            dashboard
        )

        self.configure_direction()

        self.status_label.configure(
            text=APP_NAME
        )

        self.update_editor_stats()
        self.update_favorite_button()

    def update_dashboard_stats(self):

        if not hasattr(
            self,
            "stats_label"
        ):
            return

        total = len(
            self.notes
        )

        favorites = sum(
            1
            for n in self.notes
            if n.get(
                "favorite",
                False
            )
        )

        words = sum(
            len(
                n.get(
                    "content",
                    ""
                ).split()
            )
            for n in self.notes
        )

        self.stats_label.configure(
            text=(
                f"{self.t('notes')}: {total}"
                f"   •   "
                f"{self.t('favorites')}: {favorites}"
                f"   •   "
                f"{self.t('words')}: {words}"
            )
        )

    def update_editor_stats(self):

        if not hasattr(
            self,
            "stats_label"
        ):
            return

        note = self.get_current_note()

        if not note:
            self.update_dashboard_stats()
            return

        content = note.get(
            "content",
            ""
        )

        words = len(
            content.split()
        )

        chars = len(
            content
        )

        self.stats_label.configure(
            text=(
                f"{self.t('words')}: {words}"
                f"   •   "
                f"{self.t('characters')}: {chars}"
                f"   •   "
                f"{self.t('modified')}: "
                f"{note.get('modified', '')}"
            )
        )
    def zoom_up(self):

        self.font_size = min(
            24,
            self.font_size + 1
        )

        self.update_font()

    def zoom_down(self):

        self.font_size = max(
            9,
            self.font_size - 1
        )

        self.update_font()

    def reset_zoom(self):

        self.font_size = 11
        self.update_font()

    def update_font(self):

        self.content_text.configure(
            font=(
                "Segoe UI",
                self.font_size
            )
        )

        self.zoom_label.configure(
            text=f"{self.font_size}px"
        )

        self.schedule_save()

    def focus_search(self):

        self.search_entry.focus_set()

        self.search_entry.select_range(
            0,
            tk.END
        )

    def clear_search(self):

        self.search_var.set("")
        self.category_filter_var.set(
            self.t("all")
        )
        self.filter_mode = "all"

        self.refresh_notes()

    def focus_editor(self):

        self.content_text.focus_set()

    def next_theme(self):

        old = self.theme_index

        self.theme_index = (
            self.theme_index + 1
        ) % len(THEMES)

        self.apply_theme()
        self.update_language()

        self.schedule_save()

        self.animate_theme_change(
            old
        )

    def animate_theme_change(
        self,
        old_index
    ):

        if not hasattr(
            self,
            "status_label"
        ):
            return

        frames = 5
        current = [0]

        def pulse():

            current[0] += 1

            if current[0] <= frames:

                c = self.theme()

                try:
                    self.status_label.configure(
                        fg=(
                            c["accent"]
                            if current[0] % 2
                            else c["muted"]
                        )
                    )
                except tk.TclError:
                    return

                self.animation_job = self.root.after(
                    80,
                    pulse
                )

            else:

                self.status_label.configure(
                    fg=self.theme()["muted"]
                )

        pulse()

    def animate_intro(self):

        try:
            self.root.update_idletasks()

            self.root.attributes(
                "-alpha",
                0.0
            )

            value = [0.0]

            def fade():

                value[0] += 0.08

                if value[0] >= 1.0:
                    value[0] = 1.0

                try:
                    self.root.attributes(
                        "-alpha",
                        value[0]
                    )
                except tk.TclError:
                    return

                if value[0] < 1.0:
                    self.root.after(
                        25,
                        fade
                    )

            fade()

        except tk.TclError:
            pass

    def animate_focus(self, widget):

        c = self.theme()

        original = c["text"]

        steps = [0]

        def pulse():

            steps[0] += 1

            if steps[0] <= 6:

                color = (
                    c["accent"]
                    if steps[0] % 2
                    else original
                )

                try:
                    widget.configure(
                        fg=color
                    )
                except tk.TclError:
                    return

                self.root.after(
                    90,
                    pulse
                )

            else:

                try:
                    widget.configure(
                        fg=original
                    )
                except tk.TclError:
                    pass

        pulse()
    def create_backup(self):

        self.save_data(
            silent=True
        )

        try:

            if not os.path.exists(
                DATA_FILE
            ):
                self.save_data(
                    silent=True
                )

            shutil.copy2(
                DATA_FILE,
                BACKUP_FILE
            )

            messagebox.showinfo(
                self.t("backup"),
                self.t("backup_done")
            )

        except OSError as error:

            messagebox.showerror(
                self.t("error"),
                str(error)
            )

    def restore_backup(self):

        if not os.path.exists(
            BACKUP_FILE
        ):

            messagebox.showerror(
                self.t("error"),
                self.t("backup_missing")
            )

            return

        if not messagebox.askyesno(
            self.t("restore"),
            self.t("restore_warning")
        ):
            return

        try:

            shutil.copy2(
                BACKUP_FILE,
                DATA_FILE
            )

            self.load_data()
            self.normalize_data()

            self.current_id = None

            self.refresh_categories()
            self.refresh_notes()
            self.update_language()
            self.apply_theme()
            self.show_dashboard()

            messagebox.showinfo(
                self.t("restore"),
                self.t("restore_done")
            )

        except OSError as error:

            messagebox.showerror(
                self.t("error"),
                str(error)
            )

    def export_notes(self):

        if not self.notes:

            messagebox.showinfo(
                self.t("export_title"),
                self.t("no_notes")
            )

            return

        path = filedialog.asksaveasfilename(
            title=self.t("export_title"),
            defaultextension=".json",
            filetypes=[
                ("JSON files", "*.json"),
                ("Text files", "*.txt"),
                ("Markdown files", "*.md"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:

            lower = path.lower()

            if lower.endswith(
                ".txt"
            ):

                self.export_text(
                    path
                )

            elif lower.endswith(
                ".md"
            ):

                self.export_markdown(
                    path
                )

            else:

                with open(
                    path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    json.dump(
                        {
                            "version": VERSION,
                            "notes": self.notes,
                            "categories": [
                                list(x)
                                for x in self.categories
                            ]
                        },
                        file,
                        ensure_ascii=False,
                        indent=2
                    )

            messagebox.showinfo(
                self.t("export_title"),
                self.t("export_done")
            )

        except OSError as error:

            messagebox.showerror(
                self.t("error"),
                str(error)
            )

    def export_text(self, path):

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            for note in self.notes:

                file.write(
                    "=" * 75
                    + "\n"
                )

                file.write(
                    note.get(
                        "title",
                        self.t("untitled")
                    )
                    + "\n"
                )

                file.write(
                    self.category_display(
                        note.get(
                            "category",
                            "General"
                        )
                    )
                    + "\n"
                )

                file.write(
                    "-" * 75
                    + "\n"
                )

                file.write(
                    note.get(
                        "content",
                        ""
                    )
                )

                file.write(
                    "\n\n"
                )

    def export_markdown(self, path):

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                "# KNOWLEDGE VAULT\n\n"
            )

            for note in self.notes:

                title = (
                    note.get(
                        "title",
                        self.t("untitled")
                    )
                    or self.t("untitled")
                )

                file.write(
                    "## "
                    + title
                    + "\n\n"
                )

                file.write(
                    "**Category:** "
                    + self.category_display(
                        note.get(
                            "category",
                            "General"
                        )
                    )
                    + "\n\n"
                )

                file.write(
                    note.get(
                        "content",
                        ""
                    )
                    + "\n\n"
                )

    def import_notes(self):

        path = filedialog.askopenfilename(
            title=self.t("import_title"),
            filetypes=[
                ("JSON files", "*.json"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            if not isinstance(
                data,
                dict
            ):
                raise ValueError(
                    "Invalid knowledge file."
                )

            imported = data.get(
                "notes",
                []
            )

            if not isinstance(
                imported,
                list
            ):
                raise ValueError(
                    "Invalid notes format."
                )

            existing = {
                n.get("id")
                for n in self.notes
            }

            added = 0

            for source in imported:

                if not isinstance(
                    source,
                    dict
                ):
                    continue

                note = dict(source)

                if note.get(
                    "id"
                ) in existing:
                    note["id"] = uuid.uuid4().hex

                note.setdefault(
                    "title",
                    self.t("untitled")
                )

                note.setdefault(
                    "content",
                    ""
                )

                note.setdefault(
                    "category",
                    "General"
                )

                note.setdefault(
                    "favorite",
                    False
                )

                note.setdefault(
                    "created",
                    self.short_now()
                )

                note.setdefault(
                    "modified",
                    self.short_now()
                )

                if note["category"] not in {
                    en
                    for en, _ in self.categories
                }:
                    note["category"] = "General"

                self.notes.append(
                    note
                )

                added += 1

            imported_categories = data.get(
                "categories",
                []
            )

            if isinstance(
                imported_categories,
                list
            ):

                for item in imported_categories:

                    if (
                        isinstance(item, list)
                        and len(item) == 2
                    ):

                        pair = tuple(item)

                        if pair not in self.categories:
                            self.categories.append(
                                pair
                            )

            self.refresh_categories()
            self.refresh_notes()
            self.schedule_save()

            messagebox.showinfo(
                self.t("import_title"),
                self.t(
                    "import_done"
                ).format(added)
            )

        except (
            OSError,
            ValueError,
            json.JSONDecodeError
        ) as error:

            messagebox.showerror(
                self.t("error"),
                str(error)
            )
    def create_menu(self):

        self.menu = tk.Menu(
            self.root,
            tearoff=False
        )

        self.file_menu = tk.Menu(
            self.menu,
            tearoff=False
        )

        self.file_menu.add_command(
            label=self.t("new"),
            accelerator="Ctrl+N",
            command=self.new_note
        )

        self.file_menu.add_command(
            label=self.t("save"),
            accelerator="Ctrl+S",
            command=self.manual_save
        )

        self.file_menu.add_separator()

        self.file_menu.add_command(
            label=self.t("import"),
            command=self.import_notes
        )

        self.file_menu.add_command(
            label=self.t("export"),
            command=self.export_notes
        )

        self.file_menu.add_separator()

        self.file_menu.add_command(
            label=self.t("exit"),
            command=self.on_close
        )

        self.menu.add_cascade(
            label=self.t("file"),
            menu=self.file_menu
        )

        self.tools_menu = tk.Menu(
            self.menu,
            tearoff=False
        )

        self.tools_menu.add_command(
            label=self.t("manage"),
            command=self.manage_categories
        )

        self.tools_menu.add_command(
            label=self.t("backup"),
            command=self.create_backup
        )

        self.tools_menu.add_command(
            label=self.t("restore"),
            command=self.restore_backup
        )

        self.tools_menu.add_separator()

        self.tools_menu.add_command(
            label=self.t("next_theme"),
            command=self.next_theme
        )

        self.menu.add_cascade(
            label=self.t("tools"),
            menu=self.tools_menu
        )

        self.view_menu = tk.Menu(
            self.menu,
            tearoff=False
        )

        self.view_menu.add_command(
            label=self.t("increase"),
            command=self.zoom_up
        )

        self.view_menu.add_command(
            label=self.t("decrease"),
            command=self.zoom_down
        )

        self.view_menu.add_command(
            label=self.t("reset"),
            command=self.reset_zoom
        )

        self.menu.add_cascade(
            label=self.t("settings"),
            menu=self.view_menu
        )

        self.help_menu = tk.Menu(
            self.menu,
            tearoff=False
        )

        self.help_menu.add_command(
            label=self.t("shortcuts"),
            command=self.show_shortcuts
        )

        self.help_menu.add_command(
            label=self.t("about"),
            command=self.show_about
        )

        self.menu.add_cascade(
            label=self.t("help"),
            menu=self.help_menu
        )

        self.root.configure(
            menu=self.menu
        )

    def update_menu_language(self):

        self.menu.entryconfigure(
            0,
            label=self.t("file")
        )

        self.menu.entryconfigure(
            1,
            label=self.t("tools")
        )

        self.menu.entryconfigure(
            2,
            label=self.t("settings")
        )

        self.menu.entryconfigure(
            3,
            label=self.t("help")
        )

        self.file_menu.entryconfigure(
            0,
            label=self.t("new")
        )

        self.file_menu.entryconfigure(
            1,
            label=self.t("save")
        )

        self.file_menu.entryconfigure(
            3,
            label=self.t("import")
        )

        self.file_menu.entryconfigure(
            4,
            label=self.t("export")
        )

        self.file_menu.entryconfigure(
            6,
            label=self.t("exit")
        )

        self.tools_menu.entryconfigure(
            0,
            label=self.t("manage")
        )

        self.tools_menu.entryconfigure(
            1,
            label=self.t("backup")
        )

        self.tools_menu.entryconfigure(
            2,
            label=self.t("restore")
        )

        self.tools_menu.entryconfigure(
            4,
            label=self.t("next_theme")
        )

        self.view_menu.entryconfigure(
            0,
            label=self.t("increase")
        )

        self.view_menu.entryconfigure(
            1,
            label=self.t("decrease")
        )

        self.view_menu.entryconfigure(
            2,
            label=self.t("reset")
        )

        self.help_menu.entryconfigure(
            0,
            label=self.t("shortcuts")
        )

        self.help_menu.entryconfigure(
            1,
            label=self.t("about")
        )

    def show_shortcuts(self):

        messagebox.showinfo(
            self.t("shortcuts"),
            self.t("shortcuts_text")
        )

    def show_about(self):

        messagebox.showinfo(
            self.t("about"),
            self.t("about_text")
        )
    def start_clock(self):

        def update():

            if hasattr(
                self,
                "status_label"
            ):

                if not self.dirty:
                    self.status_label.configure(
                        text=(
                            self.t("saved")
                            + "  •  "
                            + datetime.now().strftime(
                                "%H:%M:%S"
                            )
                        )
                    )

            self.clock_job = self.root.after(
                1000,
                update
            )

        update()

    def manual_save(self):

        self.save_data(
            silent=False
        )

    def on_close(self):

        if self.save_job:

            try:
                self.root.after_cancel(
                    self.save_job
                )
            except tk.TclError:
                pass

        self.save_data(
            silent=True
        )

        try:
            self.root.attributes(
                "-alpha",
                0.0
            )

            self.root.update_idletasks()

        except tk.TclError:
            pass

        self.root.destroy()




if __name__ == "__main__":

    root = tk.Tk()

    app = KnowledgeVault(
        root
    )

    root.mainloop()
