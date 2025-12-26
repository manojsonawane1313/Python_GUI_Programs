from tkinter import*
def func1():
    print("hellow manoj how are you")
root=Tk()
myfile=Menu(root)
myfile.add_command(label="one", command=func1)
root.config(menu=myfile)

root.mainloop()
