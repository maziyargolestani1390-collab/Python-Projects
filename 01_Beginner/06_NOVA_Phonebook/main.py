import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
APP_NAME = "NOVA PHONEBOOK"
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 820
MIN_WIDTH = 1080
MIN_HEIGHT = 700
DATA_DIR = Path.home() / "NOVA_PHONEBOOK"
DATABASE_PATH = DATA_DIR / "phonebook.db"
THEMES = {
    "dark": {
        "bg": "#080B10",
        "panel": "#10151D",
        "panel2": "#151B24",
        "panel3": "#1C2531",
        "border": "#293443",
        "text": "#DCE2EA",
        "white": "#F7F9FC",
        "muted": "#8995A6",
        "accent": "#D7B45A",
        "accent_hover": "#E7C76D",
        "success": "#35D18A",
        "danger": "#ED6262",
        "input": "#121821",
    },
    "light": {
        "bg": "#EEF1F5",
        "panel": "#FFFFFF",
        "panel2": "#F5F7FA",
        "panel3": "#E9EDF2",
        "border": "#D7DDE5",
        "text": "#29313D",
        "white": "#111720",
        "muted": "#697586",
        "accent": "#A47A19",
        "accent_hover": "#B88B20",
        "success": "#16895B",
        "danger": "#C63D3D",
        "input": "#F3F5F8",
    }
}
TEXT = {
    "fa": {
        "window": "NOVA • دفترچه تلفن",
        "brand": "NOVA PHONEBOOK",
        "subtitle": "دفترچه تلفن حرفه‌ای شخصی و تجاری",
        "contacts": "مخاطبین شما",
        "contacts_sub": "مدیریت سریع و حرفه‌ای اطلاعات مخاطبین",
        "contact_info": "اطلاعات مخاطب",
        "contact_sub": "اطلاعات را دقیق و مرتب ثبت کنید",
        "company_person": "نام شرکت یا شخص",
        "last_name": "نام خانوادگی",
        "phone": "شماره تلفن",
        "mobile": "شماره همراه",
        "national_id": "کد ملی شخص یا شرکت",
        "address": "آدرس",
        "postal_code": "کد پستی",
        "required": "الزامی",
        "optional": "اختیاری",
        "save": "＋  ذخیره مخاطب",
        "update": "✎  ویرایش مخاطب",
        "delete": "×  حذف مخاطب",
        "clear": "↺  فرم جدید",
        "search": "جستجو در نام، شماره، کد ملی، آدرس و سایر اطلاعات...",
        "ready": "آماده ثبت مخاطب جدید",
        "new_ready": "فرم جدید آماده ثبت مخاطب است.",
        "selected": "مخاطب انتخاب شد؛ اطلاعات آماده ویرایش است.",
        "saved": "مخاطب با موفقیت ذخیره شد.",
        "updated": "اطلاعات مخاطب با موفقیت به‌روزرسانی شد.",
        "deleted": "مخاطب با موفقیت حذف شد.",
        "phone_required": "شماره تلفن الزامی است.",
        "phone_invalid": "شماره تلفن واردشده معتبر نیست.",
        "duplicate": "این شماره تلفن قبلاً ذخیره شده است.",
        "duplicate_update": "این شماره برای مخاطب دیگری ثبت شده است.",
        "select_first": "ابتدا یک مخاطب را انتخاب کنید.",
        "delete_title": "تأیید حذف",
        "delete_question": "آیا مطمئن هستید که «{}» حذف شود؟",
        "not_found": "مخاطبی پیدا نشد",
        "try_again": "نام، شماره، کد ملی، آدرس یا کد پستی دیگری را امتحان کنید.",
        "empty": "دفترچه تلفن خالی است",
        "empty_sub": "اولین مخاطب خود را از فرم اطلاعات اضافه کنید.",
        "all": "همه مخاطبین",
        "results": "{} نتیجه",
        "results_for": "{} نتیجه برای «{}»",
        "person_without_name": "مخاطب بدون نام",
        "phone_label": "تلفن",
        "mobile_label": "همراه",
        "national_label": "کد ملی",
        "postal_label": "کد پستی",
        "theme": "تم",
        "language": "EN",
        "dark": "تیره",
        "light": "روشن",
        "close": "خروج",
        "count": "{} مخاطب",
    },
    "en": {
        "window": "NOVA • Phonebook",
        "brand": "NOVA PHONEBOOK",
        "subtitle": "Professional Personal & Business Phonebook",
        "contacts": "Your Contacts",
        "contacts_sub": "Fast and professional contact management",
        "contact_info": "Contact Information",
        "contact_sub": "Enter contact information clearly",
        "company_person": "Company or Person Name",
        "last_name": "Last Name",
        "phone": "Phone Number",
        "mobile": "Mobile Number",
        "national_id": "National ID / Company ID",
        "address": "Address",
        "postal_code": "Postal Code",
        "required": "Required",
        "optional": "Optional",
        "save": "＋  Save Contact",
        "update": "✎  Update Contact",
        "delete": "×  Delete Contact",
        "clear": "↺  New Form",
        "search": "Search name, number, ID, address and other information...",
        "ready": "Ready for a new contact",
        "new_ready": "New form is ready.",
        "selected": "Contact selected; ready to edit.",
        "saved": "Contact saved successfully.",
        "updated": "Contact updated successfully.",
        "deleted": "Contact deleted successfully.",
        "phone_required": "Phone number is required.",
        "phone_invalid": "The phone number is not valid.",
        "duplicate": "This phone number already exists.",
        "duplicate_update": "This phone number belongs to another contact.",
        "select_first": "Select a contact first.",
        "delete_title": "Confirm Delete",
        "delete_question": "Are you sure you want to delete “{}”?",
        "not_found": "No contact found",
        "try_again": "Try another name, number, ID, address or postal code.",
        "empty": "Your phonebook is empty",
        "empty_sub": "Add your first contact using the information form.",
        "all": "All Contacts",
        "results": "{} results",
        "results_for": "{} results for “{}”",
        "person_without_name": "Unnamed Contact",
        "phone_label": "Phone",
        "mobile_label": "Mobile",
        "national_label": "ID",
        "postal_label": "Postal",
        "theme": "Theme",
        "language": "FA",
        "dark": "Dark",
        "light": "Light",
        "close": "Close",
        "count": "{} contacts",
    }
}
class ContactDatabase:

    def __init__(self, path):
        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.connection = sqlite3.connect(
            str(path),
            timeout=10
        )
        self.connection.execute(
            "PRAGMA journal_mode=WAL"
        )
        self.connection.execute(
            "PRAGMA synchronous=FULL"
        )
        self.connection.execute(
            "PRAGMA foreign_keys=ON"
        )
        self.connection.execute(
            "PRAGMA busy_timeout=5000"
        )
        self.create_table()
        self.migrate_database()
    def create_table(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_person TEXT NOT NULL DEFAULT '',
                last_name TEXT NOT NULL DEFAULT '',
                phone TEXT NOT NULL UNIQUE,
                mobile TEXT NOT NULL DEFAULT '',
                national_id TEXT NOT NULL DEFAULT '',
                address TEXT NOT NULL DEFAULT '',
                postal_code TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.connection.commit()
    def migrate_database(self):
        """
        سازگاری با نسخه‌های قبلی.
        اطلاعات موجود در دیتابیس حذف نمی‌شوند.
        """
        cursor = self.connection.execute(
            "PRAGMA table_info(contacts)"
        )
        columns = {
            row[1]
            for row in cursor.fetchall()
        }
        required = {
            "company_person": "TEXT NOT NULL DEFAULT ''",
            "last_name": "TEXT NOT NULL DEFAULT ''",
            "mobile": "TEXT NOT NULL DEFAULT ''",
            "national_id": "TEXT NOT NULL DEFAULT ''",
            "address": "TEXT NOT NULL DEFAULT ''",
            "postal_code": "TEXT NOT NULL DEFAULT ''",
        }
        for column, definition in required.items():
            if column not in columns:
                self.connection.execute(
                    f"""
                    ALTER TABLE contacts
                    ADD COLUMN {column} {definition}
                    """
                )
        if "first_name" in columns:
            self.connection.execute("""
                UPDATE contacts
                SET company_person = first_name
                WHERE company_person = ''
                  AND first_name <> ''
            """)
        self.connection.commit()
    def add(
        self,
        company_person,
        last_name,
        phone,
        mobile,
        national_id,
        address,
        postal_code
    ):
        try:
            self.connection.execute(
                """
                INSERT INTO contacts (
                    company_person,
                    last_name,
                    phone,
                    mobile,
                    national_id,
                    address,
                    postal_code
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    company_person,
                    last_name,
                    phone,
                    mobile,
                    national_id,
                    address,
                    postal_code
                )
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    def update(
        self,
        contact_id,
        company_person,
        last_name,
        phone,
        mobile,
        national_id,
        address,
        postal_code
    ):
        try:
            self.connection.execute(
                """
                UPDATE contacts
                SET
                    company_person = ?,
                    last_name = ?,
                    phone = ?,
                    mobile = ?,
                    national_id = ?,
                    address = ?,
                    postal_code = ?
                WHERE id = ?
                """,
                (
                    company_person,
                    last_name,
                    phone,
                    mobile,
                    national_id,
                    address,
                    postal_code,
                    contact_id
                )
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def delete(self, contact_id):

        self.connection.execute(
            "DELETE FROM contacts WHERE id = ?",
            (contact_id,)
        )
        self.connection.commit()
    def get(self, contact_id):
        cursor = self.connection.execute(
            """
            SELECT
                id,
                company_person,
                last_name,
                phone,
                mobile,
                national_id,
                address,
                postal_code
            FROM contacts
            WHERE id = ?
            """,
            (contact_id,)
        )
        return cursor.fetchone()
    def search(self, query=""):
        query = query.strip()
        if not query:
            cursor = self.connection.execute("""
                SELECT
                    id,
                    company_person,
                    last_name,
                    phone,
                    mobile,
                    national_id,
                    address,
                    postal_code
                FROM contacts
                ORDER BY
                    company_person COLLATE NOCASE,
                    last_name COLLATE NOCASE,
                    id DESC
            """)
            return cursor.fetchall()
        pattern = f"%{query}%"
        cursor = self.connection.execute(
            """
            SELECT
                id,
                company_person,
                last_name,
                phone,
                mobile,
                national_id,
                address,
                postal_code
            FROM contacts
            WHERE
                company_person LIKE ?
                OR last_name LIKE ?
                OR phone LIKE ?
                OR mobile LIKE ?
                OR national_id LIKE ?
                OR address LIKE ?
                OR postal_code LIKE ?
                OR (
                    company_person || ' ' || last_name
                ) LIKE ?
                OR (
                    last_name || ' ' || company_person
                ) LIKE ?
            ORDER BY
                company_person COLLATE NOCASE,
                last_name COLLATE NOCASE,
                id DESC
            """,
            (
                pattern,
                pattern,
                pattern,
                pattern,
                pattern,
                pattern,
                pattern,
                pattern,
                pattern
            )
        )
        return cursor.fetchall()
    def count(self):
        cursor = self.connection.execute(
            "SELECT COUNT(*) FROM contacts"
        )
        return cursor.fetchone()[0]
    def close(self):
        if self.connection is not None:
            self.connection.close()
            self.connection = None
class PhoneBookApp:
    def __init__(self, root):
        self.root = root
        self.language = "fa"
        self.theme_name = "dark"
        self.db = ContactDatabase(
            DATABASE_PATH
        )
        self.selected_id = None
        self.contacts = []
        self.entries = {}
        self.build_window()
        self.build_interface()
        self.bind_shortcuts()
        self.refresh()
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close
        )
    def tr(self, key, *args):
        value = TEXT[self.language][key]
        if args:
            return value.format(*args)
        return value
    def build_window(self):
        self.root.title(
            self.tr("window")
        )
        self.root.geometry(
            f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
        )
        self.root.minsize(
            MIN_WIDTH,
            MIN_HEIGHT
        )

        self.root.configure(
            bg=self.colors()["bg"]
        )
    def colors(self):
        return THEMES[self.theme_name]
    def build_interface(self):
        self.main = tk.Frame(
            self.root,
            bg=self.colors()["bg"]
        )
        self.main.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=22
        )
        self.build_header()
        self.build_body()
    def build_header(self):
        c = self.colors()
        self.header = tk.Frame(
            self.main,
            bg=c["panel"],
            height=88
        )
        self.header.pack(
            fill="x",
            pady=(0, 15)
        )
        self.header.pack_propagate(False)
        self.brand_frame = tk.Frame(
            self.header,
            bg=c["panel"]
        )
        self.brand_frame.pack(
            side="right",
            padx=24
        )
        self.logo = tk.Label(
            self.brand_frame,
            text="N",
            bg=c["accent"],
            fg=c["bg"],
            font=("Arial", 21, "bold"),
            width=2
        )
        self.logo.pack(
            side="right",
            padx=(0, 12)
        )
        self.brand_text = tk.Frame(
            self.brand_frame,
            bg=c["panel"]
        )
        self.brand_text.pack(
            side="right"
        )
        self.brand_title = tk.Label(
            self.brand_text,
            text=self.tr("brand"),
            bg=c["panel"],
            fg=c["white"],
            font=("Arial", 18, "bold")
        )
        self.brand_title.pack(
            anchor="e"
        )
        self.brand_subtitle = tk.Label(
            self.brand_text,
            text=self.tr("subtitle"),
            bg=c["panel"],
            fg=c["muted"],
            font=("Tahoma", 8)
        )
        self.brand_subtitle.pack(
            anchor="e"
        )
        self.controls = tk.Frame(
            self.header,
            bg=c["panel"]
        )
        self.controls.pack(
            side="left",
            padx=22
        )
        self.theme_button = tk.Button(
            self.controls,
            text="☾",
            command=self.toggle_theme,
            bg=c["panel3"],
            fg=c["accent"],
            activebackground=c["panel3"],
            activeforeground=c["accent_hover"],
            relief="flat",
            borderwidth=0,
            cursor="hand2",
            font=("Arial", 13, "bold"),
            width=3,
            pady=5
        )
        self.theme_button.pack(
            side="left",
            padx=4
        )
        self.language_button = tk.Button(
            self.controls,
            text=self.tr("language"),
            command=self.toggle_language,
            bg=c["panel3"],
            fg=c["white"],
            activebackground=c["panel3"],
            activeforeground=c["white"],
            relief="flat",
            borderwidth=0,
            cursor="hand2",
            font=("Arial", 9, "bold"),
            width=4,
            pady=7
        )
        self.language_button.pack(
            side="left",
            padx=4
        )
        self.total_label = tk.Label(
            self.controls,
            text="",
            bg=c["panel"],
            fg=c["accent"],
            font=("Tahoma", 10, "bold")
        )
        self.total_label.pack(
            side="left",
            padx=14
        )
        self.result_label = tk.Label(
            self.controls,
            text="",
            bg=c["panel"],
            fg=c["muted"],
            font=("Tahoma", 8)
        )

        self.result_label.pack(
            side="left"
        )
    def build_body(self):
        self.body = tk.Frame(
            self.main,
            bg=self.colors()["bg"]
        )
        self.body.pack(
            fill="both",
            expand=True
        )
        self.build_form()
        self.build_contacts_panel()
    def build_form(self):
        c = self.colors()
        self.form_panel = tk.Frame(
            self.body,
            bg=c["panel"],
            width=400
        )
        self.form_panel.pack(
            side="left",
            fill="y",
            padx=(0, 15)
        )
        self.form_panel.pack_propagate(False)

        self.form_title = tk.Label(
            self.form_panel,
            text=self.tr("contact_info"),
            bg=c["panel"],
            fg=c["accent"],
            font=("Tahoma", 17, "bold")
        )
        self.form_title.pack(
            anchor="e",
            padx=27,
            pady=(23, 3)
        )
        self.form_subtitle = tk.Label(
            self.form_panel,
            text=self.tr("contact_sub"),
            bg=c["panel"],
            fg=c["muted"],
            font=("Tahoma", 8)
        )
        self.form_subtitle.pack(
            anchor="e",
            padx=27,
            pady=(0, 13)
        )
        self.entries["company_person"] = self.create_field(
            "company_person",
            required=False
        )

        self.entries["last_name"] = self.create_field(
            "last_name",
            required=False
        )

        self.entries["phone"] = self.create_field(
            "phone",
            required=True
        )

        self.entries["mobile"] = self.create_field(
            "mobile",
            required=False
        )

        self.entries["national_id"] = self.create_field(
            "national_id",
            required=False
        )

        self.entries["address"] = self.create_field(
            "address",
            required=False
        )

        self.entries["postal_code"] = self.create_field(
            "postal_code",
            required=False
        )
        self.buttons = tk.Frame(
            self.form_panel,
            bg=c["panel"]
        )
        self.buttons.pack(
            fill="x",
            padx=27,
            pady=(13, 0)
        )
        self.add_button = self.create_button(
            self.tr("save"),
            self.add_contact,
            c["accent"],
            c["bg"]
        )
        self.add_button.pack(
            fill="x",
            pady=3
        )
        self.update_button = self.create_button(
            self.tr("update"),
            self.update_contact,
            c["panel3"],
            c["white"]
        )
        self.update_button.pack(
            fill="x",
            pady=3
        )
        self.delete_button = self.create_button(
            self.tr("delete"),
            self.delete_contact,
            c["danger"],
            c["white"]
        )
        self.delete_button.pack(
            fill="x",
            pady=3
        )
        self.clear_button = self.create_button(
            self.tr("clear"),
            self.clear_form,
            c["panel3"],
            c["muted"]
        )
        self.clear_button.pack(
            fill="x",
            pady=3
        )
        self.status = tk.Label(
            self.form_panel,
            text=self.tr("ready"),
            bg=c["panel"],
            fg=c["muted"],
            font=("Tahoma", 8),
            wraplength=330,
            justify="right"
        )
        self.status.pack(
            side="bottom",
            anchor="e",
            padx=27,
            pady=17
        )
    def create_field(
        self,
        key,
        required=False
    ):
        c = self.colors()

        frame = tk.Frame(
            self.form_panel,
            bg=c["panel"]
        )
        frame.pack(
            fill="x",
            padx=27,
            pady=2
        )
        top = tk.Frame(
            frame,
            bg=c["panel"]
        )
        top.pack(
            fill="x"
        )
        label = tk.Label(
            top,
            text=self.tr(key),
            bg=c["panel"],
            fg=c["text"],
            font=("Tahoma", 8, "bold")
        )
        label.pack(
            side="right"
        )
        state = tk.Label(
            top,
            text=(
                self.tr("required")
                if required
                else self.tr("optional")
            ),
            bg=c["panel"],
            fg=(
                c["accent"]
                if required
                else c["muted"]
            ),
            font=("Tahoma", 7)
        )
        state.pack(
            side="left"
        )
        entry = tk.Entry(
            frame,
            bg=c["input"],
            fg=c["white"],
            insertbackground=c["accent"],
            selectbackground=c["accent"],
            selectforeground=c["bg"],
            relief="flat",
            borderwidth=0,
            font=("Tahoma", 9),
            justify="right"
        )
        entry.pack(
            fill="x",
            ipady=7,
            pady=(3, 0)
        )
        self.entries[key + "_label"] = label
        self.entries[key + "_state"] = state
        return entry
    @staticmethod
    def create_button(
        text,
        command,
        background,
        foreground
    ):
        return tk.Button(
            text=text,
            command=command,
            bg=background,
            fg=foreground,
            activebackground=background,
            activeforeground=foreground,
            relief="flat",
            borderwidth=0,
            cursor="hand2",
            font=("Tahoma", 9, "bold"),
            pady=9
        )
    def build_contacts_panel(self):
        c = self.colors()
        self.contacts_panel = tk.Frame(
            self.body,
            bg=c["panel"]
        )
        self.contacts_panel.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.contacts_top = tk.Frame(
            self.contacts_panel,
            bg=c["panel"]
        )

        self.contacts_top.pack(
            fill="x",
            padx=27,
            pady=24
        )
        title_frame = tk.Frame(
            self.contacts_top,
            bg=c["panel"]
        )
        title_frame.pack(
            side="right"
        )
        self.contacts_title = tk.Label(
            title_frame,
            text=self.tr("contacts"),
            bg=c["panel"],
            fg=c["white"],
            font=("Tahoma", 17, "bold")
        )
        self.contacts_title.pack(
            anchor="e"
        )
        self.contacts_subtitle = tk.Label(
            title_frame,
            text=self.tr("contacts_sub"),
            bg=c["panel"],
            fg=c["muted"],
            font=("Tahoma", 8)
        )
        self.contacts_subtitle.pack(
            anchor="e",
            pady=(3, 0)
        )
        self.search_box = tk.Frame(
            self.contacts_top,
            bg=c["input"]
        )
        self.search_box.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 25)
        )
        self.search_icon = tk.Label(
            self.search_box,
            text="⌕",
            bg=c["input"],
            fg=c["accent"],
            font=("Arial", 19, "bold")
        )
        self.search_icon.pack(
            side="left",
            padx=13
        )
        self.search = tk.Entry(
            self.search_box,
            bg=c["input"],
            fg=c["white"],
            insertbackground=c["accent"],
            relief="flat",
            borderwidth=0,
            font=("Tahoma", 9),
            justify="right"
        )
        self.search.pack(
            side="right",
            fill="both",
            expand=True,
            padx=8,
            ipady=10
        )
        self.search.bind(
            "<KeyRelease>",
            self.on_search
        )
        container = tk.Frame(
            self.contacts_panel,
            bg=c["panel"]
        )
        container.pack(
            fill="both",
            expand=True,
            padx=27,
            pady=(0, 25)
        )
        self.canvas = tk.Canvas(
            container,
            bg=c["panel"],
            highlightthickness=0
        )
        self.scrollbar = tk.Scrollbar(
            container,
            orient="vertical",
            command=self.canvas.yview
        )
        self.cards = tk.Frame(
            self.canvas,
            bg=c["panel"]
        )
        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.cards,
            anchor="nw"
        )
        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )
        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )
        self.scrollbar.pack(
            side="right",
            fill="y"
        )
        self.cards.bind(
            "<Configure>",
            self.update_scroll
        )
        self.canvas.bind(
            "<Configure>",
            self.resize_cards
        )
        self.canvas.bind_all(
            "<MouseWheel>",
            self.mousewheel
        )
    def refresh(self):
        query = self.search.get().strip()
        self.contacts = self.db.search(
            query
        )
        self.render_cards()
        total = self.db.count()
        self.total_label.config(
            text=self.tr("count", total)
        )
        if query:
            self.result_label.config(
                text=self.tr(
                    "results_for",
                    len(self.contacts),
                    query
                )
            )
        else:
            self.result_label.config(
                text=self.tr("all")
            )
        self.root.after_idle(
            self.update_scroll
        )
    def render_cards(self):
        for widget in self.cards.winfo_children():
            widget.destroy()
        if not self.contacts:
            self.render_empty_state()
            return
        for index, contact in enumerate(
            self.contacts,
            start=1
        ):
            self.create_card(
                contact,
                index
            )
    def render_empty_state(self):
        c = self.colors()
        frame = tk.Frame(
            self.cards,
            bg=c["panel2"],
            height=240
        )
        frame.pack(
            fill="x",
            pady=5
        )
        frame.pack_propagate(False)
        tk.Label(
            frame,
            text="⌕",
            bg=c["panel2"],
            fg=c["accent"],
            font=("Arial", 38)
        ).pack(
            pady=(45, 3)
        )
        query = self.search.get().strip()
        title = (
            self.tr("not_found")
            if query
            else self.tr("empty")
        )
        subtitle = (
            self.tr("try_again")
            if query
            else self.tr("empty_sub")
        )
        tk.Label(
            frame,
            text=title,
            bg=c["panel2"],
            fg=c["white"],
            font=("Tahoma", 12, "bold")
        ).pack()
        tk.Label(
            frame,
            text=subtitle,
            bg=c["panel2"],
            fg=c["muted"],
            font=("Tahoma", 8)
        ).pack(
            pady=5
        )
    def create_card(
        self,
        contact,
        index
    ):
        c = self.colors()
        (
            contact_id,
            company_person,
            last_name,
            phone,
            mobile,
            national_id,
            address,
            postal_code
        ) = contact

        name = (
            f"{company_person} {last_name}".strip()
        )
        if not name:
            name = self.tr(
                "person_without_name"
            )
        avatar = (
            name[0]
            if name
            else "☎"
        )
        card = tk.Frame(
            self.cards,
            bg=c["panel2"],
            height=108,
            cursor="hand2"
        )
        card.pack(
            fill="x",
            pady=5
        )
        card.pack_propagate(False)
        number = tk.Label(
            card,
            text=f"{index:02d}",
            bg=c["panel2"],
            fg=c["accent"],
            font=("Arial", 9, "bold"),
            width=4
        )
        number.pack(
            side="left",
            padx=8
        )
        avatar_label = tk.Label(
            card,
            text=avatar,
            bg=c["panel3"],
            fg=c["accent"],
            font=("Arial", 14, "bold"),
            width=3
        )
        avatar_label.pack(
            side="right",
            padx=14
        )
        info = tk.Frame(
            card,
            bg=c["panel2"]
        )
        info.pack(
            side="right",
            fill="both",
            expand=True
        )
        name_label = tk.Label(
            info,
            text=name,
            bg=c["panel2"],
            fg=c["white"],
            font=("Tahoma", 10, "bold")
        )
        name_label.pack(
            anchor="e",
            pady=(11, 1)
        )
        phones = (
            f"{self.tr('phone_label')}: {phone}"
        )
        if mobile:
            phones += (
                f"    •    "
                f"{self.tr('mobile_label')}: {mobile}"
            )
        phone_label = tk.Label(
            info,
            text=phones,
            bg=c["panel2"],
            fg=c["muted"],
            font=("Tahoma", 8)
        )

        phone_label.pack(
            anchor="e"
        )

        extras = []
        if national_id:
            extras.append(
                f"{self.tr('national_label')}: {national_id}"
            )

        if postal_code:
            extras.append(
                f"{self.tr('postal_label')}: {postal_code}"
            )
        if extras:
            extra_label = tk.Label(
                info,
                text="    •    ".join(extras),
                bg=c["panel2"],
                fg=c["muted"],
                font=("Tahoma", 7)
            )
            extra_label.pack(
                anchor="e",
                pady=(2, 0)
            )
        if address:
            address_text = address
            if len(address_text) > 75:
                address_text = (
                    address_text[:72] + "..."
                )
            address_label = tk.Label(
                info,
                text=address_text,
                bg=c["panel2"],
                fg=c["muted"],
                font=("Tahoma", 7)
            )
            address_label.pack(
                anchor="e",
                pady=(1, 0)
            )
        arrow = tk.Label(
            card,
            text="›",
            bg=c["panel2"],
            fg=c["muted"],
            font=("Arial", 21)
        )
        arrow.pack(
            side="right",
            padx=16
        )
        widgets = [
            card,
            number,
            avatar_label,
            info,
            arrow
        ]
        widgets.extend(
            info.winfo_children()
        )
        for widget in widgets:
            widget.bind(
                "<Button-1>",
                lambda event,
                item=contact:
                self.select_contact(item)
            )
            widget.bind(
                "<Enter>",
                lambda event,
                items=widgets:
                self.hover_card(items, True)
            )
            widget.bind(
                "<Leave>",
                lambda event,
                items=widgets:
                self.hover_card(items, False)
            )
    def hover_card(
        self,
        widgets,
        active
    ):
        color = (
            self.colors()["panel3"]
            if active
            else self.colors()["panel2"]
        )
        for widget in widgets:
            try:
                widget.configure(
                    bg=color
                )
            except tk.TclError:
                pass
    def select_contact(self, contact):

        self.selected_id = contact[0]
        keys = [
            "company_person",
            "last_name",
            "phone",
            "mobile",
            "national_id",
            "address",
            "postal_code"
        ]
        values = contact[1:]
        for key, value in zip(
            keys,
            values
        ):
            self.set_entry(
                self.entries[key],
                value
            )
        self.status.config(
            text=self.tr("selected"),
            fg=self.colors()["accent"]
        )
    def read_form(self):
        return {
            key: self.entries[key].get().strip()
            for key in (
                "company_person",
                "last_name",
                "phone",
                "mobile",
                "national_id",
                "address",
                "postal_code"
            )
        }
    def add_contact(self):
        data = self.read_form()
        phone = data["phone"]
        if not phone:
            self.show_error(
                self.tr("phone_required")
            )
            self.entries["phone"].focus_set()
            return
        if not self.valid_phone(phone):
            self.show_error(
                self.tr("phone_invalid")
            )
            self.entries["phone"].focus_set()
            return
        success = self.db.add(
            data["company_person"],
            data["last_name"],
            data["phone"],
            data["mobile"],
            data["national_id"],
            data["address"],
            data["postal_code"]
        )
        if not success:
            self.show_error(
                self.tr("duplicate")
            )
            return
        self.clear_form(
            show_message=False
        )
        self.refresh()
        self.show_success(
            self.tr("saved")
        )
    def update_contact(self):
        if self.selected_id is None:
            self.show_error(
                self.tr("select_first")
            )
            return
        data = self.read_form()
        if not data["phone"]:
            self.show_error(
                self.tr("phone_required")
            )
            return
        if not self.valid_phone(
            data["phone"]
        ):
            self.show_error(
                self.tr("phone_invalid")
            )
            return
        success = self.db.update(
            self.selected_id,
            data["company_person"],
            data["last_name"],
            data["phone"],
            data["mobile"],
            data["national_id"],
            data["address"],
            data["postal_code"]
        )
        if not success:
            self.show_error(
                self.tr("duplicate_update")
            )
            return
        self.clear_form(
            show_message=False
        )
        self.refresh()

        self.show_success(
            self.tr("updated")
        )
    def delete_contact(self):
        if self.selected_id is None:
            self.show_error(
                self.tr("select_first")
            )
            return
        contact = self.db.get(
            self.selected_id
        )
        if contact is None:
            return
        name = (
            f"{contact[1]} {contact[2]}".strip()
            or self.tr("person_without_name")
        )
        answer = messagebox.askyesno(
            self.tr("delete_title"),
            self.tr(
                "delete_question",
                name
            ),
            parent=self.root
        )
        if not answer:
            return
        self.db.delete(
            self.selected_id
        )
        self.clear_form(
            show_message=False
        )
        self.refresh()
        self.show_success(
            self.tr("deleted")
        )
    def clear_form(
        self,
        show_message=True
    ):
        self.selected_id = None
        for key in (
            "company_person",
            "last_name",
            "phone",
            "mobile",
            "national_id",
            "address",
            "postal_code"
        ):
            self.entries[key].delete(
                0,
                tk.END
            )
        self.entries[
            "company_person"
        ].focus_set()
        if show_message:
            self.status.config(
                text=self.tr("new_ready"),
                fg=self.colors()["muted"]
            )
    def on_search(self, event=None):
        self.refresh()
    @staticmethod
    def valid_phone(phone):
        allowed = set(
            "0123456789+- ()"
        )
        if any(
            char not in allowed
            for char in phone
        ):
            return False
        digits = [
            char
            for char in phone
            if char.isdigit()
        ]
        return 7 <= len(digits) <= 15
    @staticmethod
    def set_entry(
        entry,
        value
    ):
        entry.delete(
            0,
            tk.END
        )
        entry.insert(
            0,
            value
        )
    def show_error(self, text):
        self.status.config(
            text=text,
            fg=self.colors()["danger"]
        )
    def show_success(self, text):
        self.status.config(
            text=text,
            fg=self.colors()["success"]
        )
    def toggle_theme(self):
        self.theme_name = (
            "light"
            if self.theme_name == "dark"
            else "dark"
        )
        self.apply_theme()
    def toggle_language(self):
        self.language = (
            "en"
            if self.language == "fa"
            else "fa"
        )
        self.root.title(
            self.tr("window")
        )
        self.apply_language()
    def apply_theme(self):
        c = self.colors()
        self.root.configure(
            bg=c["bg"]
        )
        self.main.configure(
            bg=c["bg"]
        )
        self.body.configure(
            bg=c["bg"]
        )
        self.header.configure(
            bg=c["panel"]
        )
        self.brand_frame.configure(
            bg=c["panel"]
        )
        self.brand_text.configure(
            bg=c["panel"]
        )
        self.brand_title.configure(
            bg=c["panel"],
            fg=c["white"]
        )
        self.brand_subtitle.configure(
            bg=c["panel"],
            fg=c["muted"]
        )
        self.logo.configure(
            bg=c["accent"],
            fg=c["bg"]
        )
        self.controls.configure(
            bg=c["panel"]
        )
        self.total_label.configure(
            bg=c["panel"],
            fg=c["accent"]
        )
        self.result_label.configure(
            bg=c["panel"],
            fg=c["muted"]
        )
        self.theme_button.configure(
            bg=c["panel3"],
            fg=c["accent"],
            activebackground=c["panel3"],
            activeforeground=c["accent_hover"]
        )
        self.language_button.configure(
            bg=c["panel3"],
            fg=c["white"],
            activebackground=c["panel3"],
            activeforeground=c["white"]
        )
        self.form_panel.configure(
            bg=c["panel"]
        )
        self.form_title.configure(
            bg=c["panel"],
            fg=c["accent"]
        )
        self.form_subtitle.configure(
            bg=c["panel"],
            fg=c["muted"]
        )
        self.buttons.configure(
            bg=c["panel"]
        )
        self.status.configure(
            bg=c["panel"]
        )
        self.contacts_panel.configure(
            bg=c["panel"]
        )
        self.contacts_top.configure(
            bg=c["panel"]
        )
        self.contacts_title.configure(
            bg=c["panel"],
            fg=c["white"]
        )
        self.contacts_subtitle.configure(
            bg=c["panel"],
            fg=c["muted"]
        )
        self.search_box.configure(
            bg=c["input"]
        )
        self.search_icon.configure(
            bg=c["input"],
            fg=c["accent"]
        )
        self.search.configure(
            bg=c["input"],
            fg=c["white"],
            insertbackground=c["accent"]
        )
        self.canvas.configure(
            bg=c["panel"]
        )
        self.cards.configure(
            bg=c["panel"]
        )
        self.rebuild_form_colors()
        self.rebuild_buttons()
        self.refresh()
    def rebuild_form_colors(self):
        c = self.colors()
        for widget in self.form_panel.winfo_children():
            if widget in (
                self.buttons,
                self.status
            ):
                continue
            try:
                widget.configure(
                    bg=c["panel"]
                )
            except tk.TclError:
                pass
        for key in (
            "company_person",
            "last_name",
            "phone",
            "mobile",
            "national_id",
            "address",
            "postal_code"
        ):
            entry = self.entries[key]
            entry.configure(
                bg=c["input"],
                fg=c["white"],
                insertbackground=c["accent"],
                selectbackground=c["accent"],
                selectforeground=c["bg"]
            )
            self.entries[
                key + "_label"
            ].configure(
                bg=c["panel"],
                fg=c["text"]
            )
            required = (
                key == "phone"
            )
            self.entries[
                key + "_state"
            ].configure(
                bg=c["panel"],
                fg=(
                    c["accent"]
                    if required
                    else c["muted"]
                )
            )
    def rebuild_buttons(self):
        c = self.colors()
        self.add_button.configure(
            text=self.tr("save"),
            bg=c["accent"],
            fg=c["bg"],
            activebackground=c["accent_hover"],
            activeforeground=c["bg"]
        )
        self.update_button.configure(
            text=self.tr("update"),
            bg=c["panel3"],
            fg=c["white"],
            activebackground=c["panel3"],
            activeforeground=c["white"]
        )
        self.delete_button.configure(
            text=self.tr("delete"),
            bg=c["danger"],
            fg=c["white"],
            activebackground=c["danger"],
            activeforeground=c["white"]
        )
        self.clear_button.configure(
            text=self.tr("clear"),
            bg=c["panel3"],
            fg=c["muted"],
            activebackground=c["panel3"],
            activeforeground=c["white"]
        )
    def apply_language(self):
        self.brand_title.config(
            text=self.tr("brand")
        )
        self.brand_subtitle.config(
            text=self.tr("subtitle")
        )
        self.form_title.config(
            text=self.tr("contact_info")
        )
        self.form_subtitle.config(
            text=self.tr("contact_sub")
        )
        self.contacts_title.config(
            text=self.tr("contacts")
        )
        self.contacts_subtitle.config(
            text=self.tr("contacts_sub")
        )
        self.language_button.config(
            text=self.tr("language")
        )
        self.search.delete(
            0,
            tk.END
        )
        for key in (
            "company_person",
            "last_name",
            "phone",
            "mobile",
            "national_id",
            "address",
            "postal_code"
        ):
            self.entries[
                key + "_label"
            ].config(
                text=self.tr(key)
            )
            self.entries[
                key + "_state"
            ].config(
                text=(
                    self.tr("required")
                    if key == "phone"
                    else self.tr("optional")
                )
            )
        self.status.config(
            text=self.tr("ready"),
            fg=self.colors()["muted"]
        )
        self.rebuild_buttons()
        self.refresh()
    def update_scroll(self, event=None):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )
    def resize_cards(self, event):
        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )
    def mousewheel(self, event):
        try:
            self.canvas.yview_scroll(
                int(-event.delta / 120),
                "units"
            )
        except tk.TclError:
            pass
    def bind_shortcuts(self):
        self.root.bind(
            "<Control-f>",
            lambda event: self.focus_search()
        )
        self.root.bind(
            "<Control-n>",
            lambda event: self.clear_form()
        )
        self.root.bind(
            "<Control-s>",
            lambda event: self.add_contact()
        )
        self.root.bind(
            "<Escape>",
            lambda event: self.clear_form()
        )
        self.root.bind(
            "<Delete>",
            lambda event: self.delete_contact()
        )
        self.root.bind(
            "<F2>",
            lambda event: self.update_contact()
        )
    def focus_search(self):
        self.search.focus_set()
        self.search.select_range(
            0,
            tk.END
        )
    def close(self):
        self.db.close()
        self.root.destroy()
def main():
    root = tk.Tk()
    app = PhoneBookApp(root)
    root.mainloop()
if __name__ == "__main__":
    main()