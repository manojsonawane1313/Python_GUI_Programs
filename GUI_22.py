from tkinter import *

root = Tk()
root.geometry("500x300")
root.title("Scroll Bar")

scrollbar = Scrollbar(root)
scrollbar.pack(fill=Y, side=RIGHT)

listbox = Listbox(root, yscrollcommand=scrollbar.set)
for i in range(222):
    listbox.insert(END, f"Item {i}")

listbox.pack(fill=BOTH, expand=True)

scrollbar.config(command=listbox.yview)

root.mainloop()
