from tkinter import *
root=Tk()
root.geometry("600x300")
root.title("title of my Gui")
root.wm_iconbitmap("ico-music.ico")
root.configure(background="red")
width=root.winfo_screenwidth()
height=root.winfo_screenheight()

print(f"{width}x{height}")
button=Button(root,text="Close", command=root.destroy).pack()

root.mainloop()
