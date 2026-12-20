import tkinter as tk
from tkinter import messagebox
def submit():
    name = entry_name.get()
    family = entry_family.get()
    age = entry_age.get()
    phone = entry_phone.get()
    email = entry_email.get()
    username = entry_username.get()
    password = entry_password.get()
    message = f"""
ثبت‌نام با موفقیت انجام شد.
نام: {name}
نام خانوادگی: {family}
سن: {age}
شماره تماس: {phone}
ایمیل: {email}
نام کاربری: {username}
"""
    messagebox.showinfo("ثبت‌نام", message)
root = tk.Tk()
root.title("فرم ثبت‌نام")
root.geometry("500x420")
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
btn = tk.Button(
    root,
    text="ثبت‌نام",
    bg="green",
    fg="white",
    command=submit
)
btn.place(x=210, y=330)
root.mainloop()
