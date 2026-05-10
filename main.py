# Calculator Application
# Developed by Sharayu Ghatvisave
# Built using Python and Tkinter

import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.configure(bg="#121212")

# Input display
entry = tk.Entry(
    root,
    font=("Arial", 26, "bold"),
    bg="#1e1e1e",
    fg="white",
    insertbackground="white",
    justify="right",
    bd=0
)

entry.pack(
    fill="both",
    ipadx=8,
    ipady=25,
    padx=10,
    pady=15
)
entry.focus()

# Button click function
def press(value):
    current = entry.get()

    if value == "C":
        entry.delete(0, tk.END)

    elif value == "=":
        try:
            result = eval(current)
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif value == "⌫":
        entry.delete(len(current)-1)

    else:
        entry.insert(tk.END, value)

# Frame for buttons
frame = tk.Frame(root)
frame.pack(pady=10)
for i in range(4):
    frame.columnconfigure(i, weight=1)

for i in range(5):
    frame.rowconfigure(i, weight=1)

buttons = [
    "C", "%", "/", "*",
    "7", "8", "9", "-",
    "4", "5", "6", "+",
    "1", "2", "3", "=",
    "0", ".", "⌫"
]



row = 0
col = 0

for button in buttons:

    if button in ['+', '-', '*', '/', '=']:
        bg_color = "#ff9500"   # orange
        fg_color = "white"

    elif button == 'C':
        bg_color = "#ff3b30"   # red
        fg_color = "white"

    else:
        bg_color = "#3a3a3a"   # dark gray
        fg_color = "white"


    btn = tk.Button(
    frame,
    text=button,
    width=6,
    height=3,
    font=("Arial", 16, "bold"),
    bg=bg_color,
    fg=fg_color,
    bd=0,
    relief="flat",
    activebackground="#555",
    activeforeground="white",
    command=lambda b=button: press(b)
)
    
    btn.bind("<Enter>", lambda e: e.widget.config(bg="#555555"))
    btn.bind("<Leave>", lambda e: e.widget.config(bg=bg_color))
    
    btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#555"))
    btn.bind("<Leave>", lambda e, b=btn, c=bg_color: b.config(bg=c))


    # normal buttons
    btn.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")

    col += 1
    if col > 3:
        col = 0
        row += 1

# keyboard support
root.bind("<Key>", lambda e: press(e.char))
root.bind("<Return>", lambda e: press("="))
root.bind("<BackSpace>", lambda e: entry.delete(len(entry.get())-1, tk.END))

# OUTSIDE loop
root.mainloop()