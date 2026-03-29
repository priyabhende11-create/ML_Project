from tkinter import *

windows = Tk()
windows.title("Personal Registration Form")
windows.geometry("540x640+200+10")
windows.resizable(0, 0)

# Variables
firstname = StringVar()
lastname = StringVar()
email_var = StringVar()
gender = StringVar()
india = StringVar()
username_var = StringVar()
password_var = StringVar()
confirmpassword = StringVar()

# Country options
country = ["Algeria", "Australia", "India", "Canada", "Egypt", "France", "Nigeria", "Poland", "Senegal"]
india.set(country[0])  # Default country

# Show/hide password
def show1():
    if e5.cget('show') == '*':
        e5.config(show='')
    else:
        e5.config(show='*')

# Submit action
def submit_data():
    print("First Name:", firstname.get())
    print("Last Name:", lastname.get())
    print("Email:", email_var.get())
    print("Gender:", gender.get())
    print("Country:", india.get())
    print("Password:", password_var.get())

# Frame setup
frame = Frame(windows, width=610, height=640, bg="black", bd=8)
frame.place(x=0, y=0)

Label(frame, text="Personal Registration Form", fg="pink", bg="black",
      font=("Calibre", 20, "bold", "underline")).place(x=90, y=3)

# First Name
Label(frame, text="First Name :", fg="#97ffff", bg="black", font=("Calibre", 15, "bold", "italic")).place(x=10, y=70)
e1 = Entry(frame, textvariable=firstname, width=30, borderwidth=2)
e1.place(x=240, y=70)

# Last Name
Label(frame, text="Last Name :", fg="#97ffff", bg="black", font=("Calibre", 15, "bold", "italic")).place(x=10, y=110)
e2 = Entry(frame, textvariable=lastname, width=30, borderwidth=2)
e2.place(x=240, y=110)

# Email
Label(frame, text="Email :", fg="#97ffff", bg="black", font=("Calibre", 15, "bold", "italic")).place(x=10, y=150)
e3 = Entry(frame, textvariable=email_var, width=30, borderwidth=2)
e3.place(x=240, y=150)

# Gender
Label(frame, text="Gender :", fg="#97ffff", bg="black", font=("Calibre", 15, "bold", "italic")).place(x=10, y=200)
Radiobutton(frame, text="Male", variable=gender, value="Male", font="Tahoma:13", bg="black", fg="white").place(x=240, y=200)
Radiobutton(frame, text="Female", variable=gender, value="Female", font="Tahoma:13", bg="black", fg="white").place(x=350, y=200)

# Country
Label(frame, text="Select Country :", fg="#97ffff", bg="black", font=("Calibre", 15, "bold", "italic")).place(x=10, y=250)
dropdown = OptionMenu(frame, india, *country)
dropdown.place(x=240, y=250)
dropdown.config(width=18, font=("Calibre", 13, "bold"), fg="black")

# Password
Label(frame, text="Password :", fg="#97ffff", bg="black", font=("Calibre", 15, "bold", "italic")).place(x=10, y=350)
e5 = Entry(frame, textvariable=password_var, width=30, borderwidth=2, show="*")
e5.place(x=240, y=350)

# Show Password checkbox
Checkbutton(frame, text="Show", bg="black", fg="white", command=show1).place(x=420, y=350)

# Submit Button
Button(frame, text="Submit", width=15, borderwidth=5, height=2, bg="#7f7fff", fg="white", cursor="hand2",
       font=("Calibre", 16, "bold"), command=submit_data).place(x=150, y=500)

windows.mainloop()
