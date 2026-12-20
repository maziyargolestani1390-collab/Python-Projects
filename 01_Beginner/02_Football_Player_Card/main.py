import tkinter as tk

root = tk.Tk()
root.title("Football Card")
root.geometry("350x450")
root.configure(bg="bLACK")

card = tk.Frame(root, bg="white", bd=3, relief="solid")
card.pack(padx=20, pady=20, fill="both", expand=True)

photo = tk.Label(
    card,
    text="Cristiano Ronaldo",
    bg="lightgray",
    width=20,
    height=8,
    font=("Arial", 12)
)
photo.pack(pady=10)

tk.Label(
    card,
    text="Cristiano Ronaldo",
    font=("Arial", 16, "bold"),
    bg="white"
).pack()

tk.Label(
    card,
    text="Country: Portugal",
    bg="white",
    font=("Arial", 11)
).pack()

tk.Label(
    card,
    text="Club: Al-Nassr",
    bg="white",
    font=("Arial", 11)
).pack()

tk.Label(
    card,
    text="""Position : Forward
Goals : 900+

Ballon d'Or : 5
Champions League : 5
""",
    bg="white",
    justify="left",
    font=("Arial", 11)
).pack(pady=10)

tk.Label(
    card,
    text="Legend of Football",
    bg="white",
    fg="blue",
    font=("Arial", 12, "bold")
).pack(pady=10)

root.mainloop()
