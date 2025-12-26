from tkinter import* 

root=Tk()
root.geometry("650x450")
root.title("my gui with manoj")

#important label options

# text= adds the text
# bg= background
# fg=foreground
# font=sets the font  ex: font=("comicsansms",19, "bold")
# padx= x padding
# pady= y padding
# relif=border styling =SUNKEN, RAISED, GROOVE, RIDGE (use after borderwidth)

variable=Label(text="Hrithik Roshan was born in Mumbai, Maharashtra. While he did have roles\n as a child actor, his film debut in Kaho Naa\n… Pyaar Hai won him critical acclaim, as well as\n two Filmfare Awards for Best Actor and Best Male Debut. \nHrithik has won six Filmfare Awards as well as nine IIFA awards\n. ",
               bg="yellow",
               fg="black", 
               padx=90, 
               pady=90, 
               font=("comicsansms",19, "bold"),
               borderwidth=15,
               relief=SUNKEN)
variable.pack(expand=YES, anchor="se")     #if you use fill =BOTH then it anchor will not work
root.mainloop()