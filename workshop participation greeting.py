from tkinter import *
from datetime import date

root = Tk()
root.title("Getting started with widgets")
root.geometry('400x400')

lbl=Label(text= "hey there" ,fg="black",bg='purple',height=2,width=100)


name_lbl=Label(text="Full name",bg='lightblue')
nameentry=Entry()


def display():
     name= nameentry.get()

     global message

     message="welcome to the application!\n Thank you for participating \n Today's date is :"

     greet="Hello"+ name+ "\n"


     text_box.insert(END,greet)
     text_box.insert(END,message)
     text_box.insert(END,date.today())
     


text_box=Text(height=4)   


btn = Button(text="press me!", command=display, height=1,bg='blue',fg='black')



lbl.pack()
name_lbl.pack()
nameentry.pack()
btn.pack()
text_box.pack()

root.mainloop()
