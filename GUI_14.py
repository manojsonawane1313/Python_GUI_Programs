from tkinter import*
root=Tk()
canvas_width=700
canvas_height=400
root.geometry(f"{canvas_width}x{canvas_height}")
can_widget=Canvas(root, width=canvas_width, height=canvas_height)
can_widget.pack()
can_widget.create_line(0, 0, 700, 400 ,fill="red")
can_widget.create_line(0,400,700,0 ,fill="blue")
can_widget.create_rectangle(100,100,600,300)
can_widget.create_text(350,200,text="manoj sonawane")
can_widget.create_oval(100,100,600,300)

root.mainloop()