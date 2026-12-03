
from tkinter import *
from tkinter import messagebox, filedialog


window = Tk()

window.geometry("1100x550")
window.title("Student Information and Marks Logger")
window.config(background="lavender")

student_report = {}
percentage = 0
science_mark = 0
math_mark = 0
name = ""
roll = 0


percentage_label = Label(window,font=("arial",20),width=14)
percentage_label.place(x=730,y=200)

def calculate_percentage():
    science_mark = int(science_entry.get())
    math_mark = int(maths_entry.get())

    percentage = int(((science_mark + math_mark) / 200) * 100)
    percentage_label.config(text=str(percentage) + "%")

def update_add():
    global percentage, science_mark, math_mark

    name = str(name_entry.get())
    roll = roll_entry.get()

    student_report[name] = (roll,percentage, science_mark, math_mark)
    if name not in textbox.get(0,END):
        textbox.insert(END,name)
        messagebox.showinfo("Student Grades Added","Your Grades Have Been Added")

def edit():
    selected_name = textbox.get(textbox.curselection())
    student_info = student_report[selected_name]

    name_entry.delete(END,0)
    roll_entry.delete(END,0)
    science_entry.delete(END,0)
    maths_entry.delete(END,0)

    name_entry.insert(0,selected_name)
    roll_entry.insert(0,student_info[0])
    percentage_label.insert(0,student_info[1])
    science_entry.insert(0,student_info[2])
    maths_entry.insert(0,student_info[3])


title = Label(window,text="Student Report Log",font=("arial",30),bg="lavender")
title.place(x=320,y=20)

name_title = Label(window,text="Name:",font=("arial",20),bg="lavender")
name_title.place(x=50,y=100)

roll_title = Label(window,text="Roll Number:",font=("arial",20),bg="lavender")
roll_title.place(x=50,y=150)

science_title = Label(window,text="Science Marks:",font=("arial",20),bg="lavender")
science_title.place(x=520,y=100)

maths_title = Label(window,text="Maths Marks:",font=("arial",20),bg="lavender")
maths_title.place(x=520,y=150)

percentage_title = Label(window,text="Percentage:",font=("arial",20),bg="lavender")
percentage_title.place(x=520,y=200)

name_entry = Entry(window,font=("arial",20),width=17)
name_entry.place(x=220,y=100)

roll_entry = Entry(window,font=("arial",20),width=17)
roll_entry.place(x=220,y=150)

science_entry = Entry(window,font=("arial",20),width=15)
science_entry.place(x=730,y=100)

maths_entry = Entry(window,font=("arial",20),width=15)
maths_entry.place(x=730,y=150)

textbox = Listbox(window,width=80,height=8,font=("arial",15))
textbox.place(x=60,y=260)

edit_button = Button(window,text="Edit",font=("arial",15),width=10,command=edit)
edit_button.place(x=60,y=480)

delete_button = Button(window,text="Delete",font=("arial",15),width=10)
delete_button.place(x=230,y=480)

open_button = Button(window,text="Open",font=("arial",15),width=10)
open_button.place(x=400,y=480)

update_button = Button(window,text="Update/Add",font=("arial",15),width=12,command=update_add)
update_button.place(x=570,y=480)

save_button = Button(window,text="Save",font=("arial",15),width=10)
save_button.place(x=790,y=480)

calculate_button = Button(window,text="Calculate", font=("arial",15), command= calculate_percentage)
calculate_button.place(x=980,y=200)


window.mainloop()