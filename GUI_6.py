
from tkinter import*


root = Tk()
root.title("Image Display")
root.geometry("800x600")


image = PhotoImage(file="pic.png")  
label = Label(image=image)
label.pack()


root.mainloop()
