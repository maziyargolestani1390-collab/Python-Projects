import tkinter as tk
from tkinter import messagebox


def buy_course():
    messagebox.showinfo(
        "خرید دوره",
        "این فقط یک دمو است؛ درگاه پرداخت یا ثبت سفارش واقعی متصل نیست."
    )


root = tk.Tk()
root.title("کارت محصول")
root.geometry("420x330")
root.configure(bg="#E8F0FE")

card = tk.Frame(root, bg="white", bd=2, relief="groove")
card.place(x=35, y=25, width=350, height=260)

title = tk.Label(
    card,
    text="دوره آموزش پایتون",
    font=("Tahoma", 16, "bold"),
    bg="white",
    fg="#0D47A1"
)
title.pack(pady=10)

teacher = tk.Label(
    card,
    text="مدرس:محمدمهدي گلستاني",
    font=("Tahoma", 11),
    bg="white"
)
teacher.pack()

price = tk.Label(
    card,
    text="قیمت: ۹۹۰,۰۰۰ تومان",
    font=("Tahoma", 11),
    bg="white",
    fg="green"
)
price.pack(pady=5)

duration = tk.Label(
    card,
    text="مدت دوره: ۲۰ ساعت",
    font=("Tahoma", 11),
    bg="white"
)
duration.pack()

level = tk.Label(
    card,
    text="سطح: مقدماتی تا پیشرفته",
    font=("Tahoma", 11),
    bg="white"
)
level.pack()

description = tk.Label(
    card,
    text="یادگیری پروژه‌محور پایتون\nهمراه با مثال‌های عملی",
    font=("Tahoma", 10),
    bg="white",
    justify="center"
)
description.pack(pady=10)

btn = tk.Button(
    card,
    text="خرید دوره",
    bg="#1976D2",
    fg="white",
    font=("Tahoma", 11, "bold"),
    command=buy_course
)
btn.pack(pady=8)

root.mainloop()
