from tkinter import*

root=Tk()
root.geometry("500x300")
root.title("slider")

label=Label(root, text="how many dollars do you want?").pack()
myslider1=Scale(root, from_= 0,to=100).pack()

myslider2=Scale(root, from_= 0,to=100, orient=HORIZONTAL).pack()


root.mainloop()