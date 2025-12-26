from tkinter import *
root=Tk()
root.geometry("800x550")

def func1():
    print(f"the value of username is: {uservalue.get()}")
    print(f"the value of password is: {passvalue.get()}")

user=Label(root, text="username")
password=Label(root,text="password")

user.grid(row=0, column=0)
password.grid(row=1 ,column=0)

uservalue=StringVar()
passvalue=StringVar()

userentry=Entry(textvariable=uservalue)
passentry=Entry(textvariable=passvalue)

userentry.grid(row=0,column=1)
passentry.grid(row=1,column=1)

b1=Button(text="submit", command=func1).grid()
root.mainloop()