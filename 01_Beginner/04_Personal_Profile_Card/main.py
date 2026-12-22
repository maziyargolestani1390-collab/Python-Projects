import tkinter as tk
from tkinter import font
from tkinter import messagebox
import webbrowser

PORTFOLIO_URL = ""  # Add a real portfolio URL to enable the button.


def open_portfolio():
    if not PORTFOLIO_URL:
        messagebox.showinfo(
            "Portfolio",
            "A portfolio URL has not been configured yet.",
        )
        return
    webbrowser.open(PORTFOLIO_URL)


root = tk.Tk()
root.title("Personal Profile")
root.geometry("420x320")
root.configure(bg="#1f2937")

title_font = font.Font(family="Arial", size=18, weight="bold")
text_font = font.Font(family="Arial", size=11)

card = tk.Frame(root, bg="#374151", bd=2, relief="ridge")
card.place(relx=0.5, rely=0.5, anchor="center", width=360, height=240)

tk.Label(
    card,
    text="Maziyar Golestani",
    bg="#374151",
    fg="white",
    font=title_font,
).pack(pady=(18, 5))

tk.Label(
    card,
    text="Python Developer | Web Designer",
    bg="#374151",
    fg="#60a5fa",
    font=text_font,
).pack()

tk.Label(
    card,
    text="Skills:\n• Python\n• Web Design\n• Programming\n• Student",
    justify="left",
    bg="#374151",
    fg="white",
    font=text_font,
).pack(pady=13)

tk.Button(
    card,
    text="Visit Portfolio",
    bg="#2563eb",
    fg="white",
    relief="flat",
    padx=10,
    pady=5,
    command=open_portfolio,
).pack()

root.mainloop()
