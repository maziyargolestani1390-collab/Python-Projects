import re
import tkinter as tk
from tkinter import messagebox


def submit():
    name = entry_name.get().strip()
    family = entry_family.get().strip()
    age_text = entry_age.get().strip()
    phone = entry_phone.get().strip()
    email = entry_email.get().strip()
    username = entry_username.get().strip()
    password = entry_password.get()

    if not all((name, family, age_text, phone, email, username, password)):
        messagebox.showwarning("اطلاعات ناقص", "لطفاً همه فیلدها را تکمیل کنید.")
        return

    try:
        age = int(age_text)
        if not 1 <= age <= 120:
            raise ValueError
    except ValueError:
        messagebox.showwarning("سن نامعتبر", "سن باید عددی بین ۱ تا ۱۲۰ باشد.")
        return

    if not re.fullmatch(r"[0-9+()\-\s]{7,20}", phone):
        messagebox.showwarning("شماره نامعتبر", "شماره تماس را بررسی کنید.")
        return

    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        messagebox.showwarning("ایمیل نامعتبر", "یک آدرس ایمیل معتبر وارد کنید.")
        return

    if len(username) < 3:
        messagebox.showwarning("نام کاربری نامعتبر", "نام کاربری باید حداقل ۳ کاراکتر باشد.")
        return

    if len(password) < 8:
        messagebox.showwarning("رمز عبور ضعیف", "رمز عبور باید حداقل ۸ کاراکتر باشد.")
        return

    messagebox.showinfo(
        "اعتبارسنجی انجام شد",
        f"اطلاعات فرم معتبر است.\nنام: {name}\nنام خانوادگی: {family}\n"
        f"سن: {age}\nشماره تماس: {phone}\nایمیل: {email}\n"
        f"نام کاربری: {username}\n\n"
        "این پروژه نمایشی است؛ اطلاعات در پایگاه داده ذخیره نمی‌شوند.",
    )


root = tk.Tk()
root.title("فرم ثبت‌نام")
root.geometry("500x420")
root.resizable(False, False)

tk.Label(root, text="نام").place(x=380, y=30)
tk.Label(root, text="نام خانوادگی").place(x=330, y=70)
tk.Label(root, text="سن").place(x=390, y=110)
tk.Label(root, text="شماره تماس").place(x=330, y=150)
tk.Label(root, text="ایمیل").place(x=380, y=190)
tk.Label(root, text="نام کاربری").place(x=330, y=230)
tk.Label(root, text="رمز عبور").place(x=340, y=270)

entry_name = tk.Entry(root, width=25)
entry_name.place(x=120, y=30)
entry_family = tk.Entry(root, width=25)
entry_family.place(x=120, y=70)
entry_age = tk.Entry(root, width=25)
entry_age.place(x=120, y=110)
entry_phone = tk.Entry(root, width=25)
entry_phone.place(x=120, y=150)
entry_email = tk.Entry(root, width=25)
entry_email.place(x=120, y=190)
entry_username = tk.Entry(root, width=25)
entry_username.place(x=120, y=230)
entry_password = tk.Entry(root, width=25, show="*")
entry_password.place(x=120, y=270)

tk.Button(
    root,
    text="بررسی اطلاعات",
    bg="green",
    fg="white",
    command=submit,
).place(x=200, y=330)

root.mainloop()
