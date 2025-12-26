
from tkinter import *

root = Tk()
root.minsize(400, 300)
root.title("menus and submenus")

def func():
    print("function is created")

def func2():
        print("this is second function")


filemenu=Menu(root)

m1=Menu(filemenu, tearoff=0)
m1.add_command(label="nw project",command=func)
m1.add_separator()
m1.add_command(label="save",command=func)
m1.add_command(label="save As", command=func)
m1.add_command(label="print",command=func)
root.config(menu=filemenu)
filemenu.add_cascade(label="file1", menu=m1)

m2=Menu(filemenu, tearoff=0)
m2.add_command(label="cut",command=func)
m2.add_separator()
m2.add_command(label="copy",command=func)
m2.add_command(label="paste", command=func)
m2.add_command(label="find",command=func)
root.config(menu=filemenu)
filemenu.add_cascade(label="Edit", menu=m2)

m3=Menu(filemenu, tearoff=0)
m3.add_command(label="help",command=func2)
root.config(menu=filemenu)
filemenu.add_cascade(label="help",menu=m3)


root.mainloop()
