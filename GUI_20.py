from tkinter import*
import tkinter.messagebox as message
def func2():
    message.showinfo("info", f"your order is:{var.get()} ")
   

root=Tk()
root.title("radio button")
root.geometry("500x300")

label=Label(root, 
            text="what would you like to have sir? ",
            justify=LEFT,
            padx=14, 
            pady=17, 
            font="lucida 19 bold")
label.pack()

var=IntVar()

radio=Radiobutton(root, 
                  text="dosa", 
                  variable="var", 
                  value=1).pack(anchor="w")

radio=Radiobutton(root, 
                  text="etli", 
                  variable="var", 
                  value=2).pack(anchor="w")

radio=Radiobutton(root, 
                  text="samber", 
                  variable="var", 
                  value=3).pack(anchor="w")

button=Button(root,text="order now", command=func2).pack()



root.mainloop()