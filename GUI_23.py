from tkinter import *

def time():
    statusvar.set("busy...")
    sbar.update()
    import time
    time.sleep(2)
    statusvar.set("ready now")


root = Tk()
root.geometry("500x300")
root.title("Status Bar")

statusvar = StringVar()
statusvar.set("Ready")

sbar = Label(root,
             textvariable=statusvar,
             relief=SUNKEN,
             anchor="w")
sbar.pack(side=BOTTOM, fill=X)

Button(root, text="Upload",command=time).pack()



root.mainloop()
