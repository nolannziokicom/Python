from tkinter import *

root=Tk()

root.title("Number pad")
root.geometry("300x300")

frame= Frame(master=root,height=200,width=360,bg='black')

num=[[9,8,7],
     [6,5,4],
     [3,2,1],
     ['#',0,"*"]]

for i in range(4):
    root.columnconfigure(i,weight=1,minsize=80)
    root.rowconfigure(i,weight=1,minsize=45)

    for j in range(0,3):
        frame=Frame(master=root,relief=RAISED, borderwidth=5)

        frame.grid(row=i, column=j)
        label=Label(master=frame,text=num[i][j], bg='orange')
        label.pack(padx=3,pady=3)


root.mainloop()