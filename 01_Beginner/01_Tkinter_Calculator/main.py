import tkinter as tk
def click(value):
    entry.insert(tk.END, value)
def clear():
    entry.delete(0, tk.END)
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)
entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.pack(fill="x", padx=10, pady=10)
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == "=":
            tk.Button(
                frame,
                text=btn,
                font=("Arial", 18),
                command=calculate
            ).pack(side="left", expand=True, fill="both")
        else:
            tk.Button(
                frame,
                text=btn,
                font=("Arial", 18),
                command=lambda x=btn: click(x)
            ).pack(side="left", expand=True, fill="both")
tk.Button(
    root,
    text="C",
    font=("Arial", 18),
    bg="red",
    fg="white",
    command=clear
).pack(fill="x", padx=10, pady=10)
root.mainloop()
