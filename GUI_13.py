from tkinter import*
root=Tk()
root.geometry("600x549")
def func():
    print(f"{namevalue.get(),
             phonevalue.get(), 
             gendervalue.get(),
             emergencyvalue.get(), 
             paymentmodevalue.get(), 
             checkvalue.get() }")
    
    with open("records.txt", "a") as f:
        f.write(f"{namevalue.get(), 
                   phonevalue.get(), 
                   gendervalue.get(),
                   emergencyvalue.get(),
                   paymentmodevalue.get(), 
                   checkvalue.get() }\n")



label=Label(root,text="welcome to manojs courses ", 
            font="comicsansms 16 bold", padx=110 , pady=30).grid(row=0)

name=Label(root,text="name").grid(row=1, column=0)
phone=Label(root,text="phone").grid(row=2, column=0)
gender=Label(root,text="gender").grid(row=3, column=0)
emergency=Label(root,text="emergency").grid(row=4)
paymentmode=Label(root,text="payment mode").grid(row=5)

namevalue=StringVar()
phonevalue=StringVar()
gendervalue=StringVar()
emergencyvalue=StringVar()
paymentmodevalue=StringVar()
checkvalue=IntVar()

name_entry=Entry(textvariable=namevalue).grid(row=1, column=1)
phone_entry=Entry(textvariable=phonevalue).grid(row=2, column=1)
gender_entry=Entry(textvariable=gendervalue).grid(row=3, column=1)
emergency_entry=Entry(textvariable=emergencyvalue).grid(row=4, column=1)
paymentmode_entry=Entry(textvariable=paymentmodevalue).grid(row=5, column=1)

checkpoint=Checkbutton(root,text="check_1", variable=checkvalue).grid()
button=Button(root,text="submit", command=func).grid()



root.mainloop()