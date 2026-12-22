import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("دوز (Tic-Tac-Toe)")
root.geometry("300x320")
player = "X"
buttons = []
def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in wins:
        if buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"] != "":
            messagebox.showinfo("Game Over", f"Player {buttons[a]['text']} Wins!")
            reset()
            return
    if all(btn["text"] != "" for btn in buttons):
        messagebox.showinfo("Game Over", "Draw!")
        reset()
def click(index):
    global player
    if buttons[index]["text"] == "":
        buttons[index]["text"] = player
        if player == "X":
            player = "O"
        else:
            player = "X"
        check_winner()
def reset():
    global player
    player = "X"
    for btn in buttons:
        btn["text"] = ""
for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: click(i)
        )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)
root.mainloop()
