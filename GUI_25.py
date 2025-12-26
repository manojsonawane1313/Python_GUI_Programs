from tkinter import *

def click(event):
    global scvalue
    value1 = event.widget.cget("text")
    current_text = scvalue.get()

    if value1 == "=":
        try:
            if current_text:
                value = eval(current_text)
                scvalue.set(value)

        except Exception as e:
            scvalue.set("Error")

    elif value1 == "C":
        scvalue.set("")

    else:
        scvalue.set(current_text + value1)

root = Tk()
root.geometry("600x900")
root.title("Calculator")

scvalue = StringVar()

screen = Entry(root, textvariable=scvalue, font="lucida 40 bold")
screen.pack(fill=X, ipadx=8, pady=7, padx=7)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

# Create buttons and add them to the grid
for row in buttons:
    f = Frame(root, bg="grey")
    for text in row:
        b = Button(f, text=text, padx=12, pady=12, font="lucida 12 bold")
        b.pack(padx=12, pady=12, side=LEFT)
        b.bind("<Button-1>", click)
    f.pack(pady=7, padx=7)

# Run the main loop
root.mainloop()
