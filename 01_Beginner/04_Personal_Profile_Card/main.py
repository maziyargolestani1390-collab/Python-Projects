import tkinter as tk
from tkinter import font

root = tk.Tk()
root.title("Personal Profile")
root.geometry("420x300")
root.configure(bg="#1f2937")

title_font = font.Font(family="Arial", size=18, weight="bold")
text_font = font.Font(family="Arial", size=11)

card = tk.Frame(root, bg="#374151", bd=2, relief="ridge")
card.place(relx=0.5, rely=0.5, anchor="center", width=360, height=220)

tk.Label(
    card,
    text="Maziyar Golestani",
    bg="#374151",
    fg="white",
    font=title_font
).pack(pady=(20, 5))

tk.Label(
    card,
    text="Python Developer | Web Designer",
    bg="#374151",
    fg="#60a5fa",
    font=text_font
).pack()

tk.Label(
    card,
    text=(
        "Skills:\n"
        "• maziar"
        "• golestanni"
        "• prigrammer"
        "• student"
    ),
    justify="left",
    bg="#374151",
    fg="white",
    font=text_font
).pack(pady=15)

tk.Button(
    card,
    text="Visit Portfolio",
    bg="#2563eb",
    fg="white",
    relief="flat",
    padx=10,
    pady=5
).pack()

root.mainloop()
