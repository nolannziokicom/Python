from tkinter import *

root=Tk()
root.title("Log in application")
root.geometry("500x500")

frame=Frame(master=root,height=300,width=300,bg='darkgray')

lbl1=Label(frame,text="Full name", bg='purple',fg='black',width=12)
lbl2=Label(frame,text="Password", bg='darkblue',fg='black',width=12)
lbl3=Label(frame,text="Email ID", bg='cyan',fg='black',width=12)

name_entry=Entry(frame)
pass_entry=Entry(frame,show="$")
email_entry=Entry(frame,show="#")

def display():
    name=name_entry.get()
    greet="Hey"+" "+ name
    message="\nCongratulations for your new account"
    textbox.insert(END,greet)
    textbox.insert(END,message)

textbox=Text(bg="lightgray",fg='black')

btn=Button(text="Create Account",command=display,bg='indigo',fg="lightgray")


frame.place(x=20,y=0)
lbl1.place(x=20,y=20)

name_entry.place(x=150,y=20)
lbl2.place(x=20,y=80)

email_entry.place(x=150,y=80)
lbl3.place(x=20,y=140)

pass_entry.place(x=150,y=140)
btn.place(x=130,y=210)
textbox.place(y=250)

root.mainloop()