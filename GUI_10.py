from tkinter import *
root=Tk()
root.geometry("800x500")

def func1():
    print("this is first operation: ")

def func2():
        print("this is second operation")

def func3():
            print("this is third operation")

frame=Frame(root,
            bg="yellow",
            borderwidth=15, 
            relief="sunken" ,
            pady=50,
            padx=50)

frame.pack(fill=Y, 
           side=LEFT,
           padx=50,
           pady=50)

b1=Button(frame,
          bg="black",
          fg="white",
          text="this is first line",
          command=func1)
b1.pack()

b2=Button(frame,
          text="this is second line",
          bg="white",
          fg="black",
          command=func2)
b2.pack(pady=30)

b3=Button(frame,
          text="this is third line",
          bg="white",
          fg="black",
          command=func3)
b3.pack()

root.mainloop()