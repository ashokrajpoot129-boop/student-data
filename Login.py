from tkinter import *
from tkinter import ttk
from tkcalendar import Calendar,DateEntry
from PIL import Image,ImageTk 
import datetime
from tkinter import messagebox
# from tkinter import ttk


    
top=Tk()
top.geometry('1200x600')
top.title("WLLCOME TO ASHOK RAJPUT")
top.iconbitmap(r"")

def ShowPasaword():
    if e1.cget('show') == "*":
        e1.config(show='')
    else:
        e1.config(show='*')



def FetchLogin():
    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='AK1234',db='jeetu')
    cur=db.cursor()
    cur.execute("select * from admin where name =%s and password =%s",(e.get(),e1.get()))
    row =cur.fetchone()
    if row==None:
        messagebox.showerror("Error","Invalid User Name And Password")
    else:
        top.destroy()
        import free

homeimg=ImageTk.PhotoImage(file=r"c:\Users\HP\Pictures\foil_competition_sports_fencing_icon.webp")
L=Label(top,image=homeimg)
L.pack()

l1=Label(top,text='Log In',fg='black',font=('Arial 25 bold'))
l1.place(x=500,y=50)

l2=Label(top,text='Name',fg='black',font=('Arial 20 bold'))
l2.place(x=200,y=150)
e=Entry(top,font=('Arial 15 bold'))
e.place(x=300,y=150)

l3=Label(top,text='Pasword',fg='black',font=('Arial 20 bold'))
l3.place(x=160,y=200)

e1=Entry(top,font=('Arial 15 bold'),show="*")
e1.place(x=300,y=200)

b1=Button(top,text='Login',font=('Arial 11 bold'),command=FetchLogin)
b1.place(x=300,y=300)

cb=Checkbutton(top,command=ShowPasaword)
cb.place(x=550,y=200)

top.mainloop()
