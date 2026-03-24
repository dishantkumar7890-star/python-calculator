from tkinter import *

root = Tk()
root.geometry("300x400")
root.title("Calculator")

exp = ""
var = StringVar()

# -------- FUNCTIONS --------
def press(val):
    global exp
    exp += str(val)
    var.set(exp)

def equal():
    global exp
    try:
        exp = str(eval(exp))
        var.set(exp)
    except:
        var.set("Error")
        exp = ""

def clear():
    global exp
    exp = ""
    var.set("")

# -------- KEYBOARD --------
def key(event):
    global exp
    k = event.char

    if k in "0123456789+-*/.%":
        press(k)
    elif event.keysym == "Return":   # Enter
        equal()
    elif event.keysym == "BackSpace":
        exp = exp[:-1]
        var.set(exp)
    elif event.keysym == "Escape":   # ESC → clear
        clear()

root.bind("<Key>", key)

# -------- DISPLAY --------
Entry(root, textvar=var, font="Arial 20", justify="right").pack(fill="both")

# -------- BUTTONS --------
buttons = [
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0",".","=","+"],
    ["C"]
]

for row in buttons:
    f = Frame(root)
    f.pack(expand=True, fill="both")

    for btn in row:
        action = (
            equal if btn == "=" else
            clear if btn == "C" else
            lambda x=btn: press(x)
        )

        Button(f, text=btn, font="Arial 14", command=action)\
            .pack(side=LEFT, expand=True, fill="both")

root.mainloop()
