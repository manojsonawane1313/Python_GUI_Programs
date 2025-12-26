from tkinter import *
root=Tk()
root.geometry("900x750")

f1=Frame(root, bg="grey", 
         borderwidth=6, 
         relief="sunken")
f1.pack(expand=YES, 
        fill=Y, 
        anchor="nw",
        pady=22 )


f2=Frame(root, bg="blue", 
         borderwidth=9, 
         relief="groove") 
f2.pack(expand=YES, 
        fill=Y, 
        anchor="sw",
        pady=11)

l1=Label(f1, text="my first project tkinter",
         bg="red",
         fg="white",
         font=("Helvetica",18,"bold"))
l1.pack(expand=YES, fill=BOTH)

l2=Label(f2, text="second project of tkinter",
            bg="yellow", 
            fg="black", 
            font=("Helvetica",18,"bold"))
l2.pack(expand=YES, fill=BOTH)

root.mainloop()
