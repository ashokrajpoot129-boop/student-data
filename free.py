from tkinter import *
from tkinter import ttk
from tkcalendar import Calendar,DateEntry
from PIL import Image,ImageTk 
import datetime
from tkinter import messagebox
# from tkinter import SQL

  
top=Tk()
top.geometry('1400x600')
top.title("WLLCOME TO ASHOK RAJPUT")

def UpdateForm():
    top2 =Toplevel()
    top2.geometry('1200x600')
    top2.title('UpdateForm')
    def UpdateRecord():
        k=e.get()
        k1=e1.get()
        k2=int(e2.get())
        k3=int(e3.get())
        k4=tata.get()
        format = '%m/%d/%y'   
        k5 = cal.get()
        data = datetime.datetime.strptime(k5, format)
        n = data.strftime('%Y-%m-%d')
        k6=e4.get()
        import pymysql as sql
        db=sql.connect(host='localhost',user='root',password='AK1234',db='jeetu')
        cur=db.cursor()
        r=(k1,k2,k3,k4,n,k6,k)
       
        bata="update emp set Lastname=%s,age=%s,Contact=%s,Course=%s,DOB=%s,Address=%s where Name=%s"
        result=cur.execute(bata,r)

        if(result>0):
           messagebox.showinfo("result","Record Update  successfully")
        else:
           messagebox.showinfo("result","Record not Update ")
        db.commit()

    homeimg=ImageTk.PhotoImage(file=r"c:\Users\HP\Pictures\ChatGPT Image Jan 8, 2026, 08_19_32 AM.png")
    L=Label(top2,image=homeimg)
    L.place()


    t=['Select','Python','ML','Sql','Datascience','Java','Fullstack']


    l1=Label(top2,text='Update Record',fg='black',font=('Arial 25 bold'))
    l1.place(x=500,y=50)

    l2=Label(top2,text='Name',fg='black',font=('Arial 20 bold'))
    l2.place(x=200,y=150)
    e=Entry(top2,font=('Arial 15 bold'))
    e.place(x=300,y=150)


    l3=Label(top2,text='LastName',fg='black',font=('Arial 20 bold'))
    l3.place(x=160,y=200)
    e1=Entry(top2,font=('Arial 15 bold'))
    e1.place(x=300,y=200)


    l4=Label(top2,text='Age',fg='black',font=('Arial 20 bold'))
    l4.place(x=200,y=250)

    e2=Entry(top2,font=('Arial 15 bold'))
    e2.place(x=300,y=250)

    l5=Label(top2,text='Contact',fg='black',font=('Arial 20 bold'))
    l5.place(x=180,y=300)
    e3=Entry(top2,font=('Arial 15 bold'))
    e3.place(x=300,y=300)

    l6=Label(top2,text='Course',fg='black',font=('Arial 20 bold'))
    l6.place(x=170,y=350)

    tata=ttk.Combobox(top2, value=t, font=('Arial 15 bold') ,width=18)
    tata.place(x=300,y=350)

    l7=Label(top2,text='DOB',fg='black',font=('Arial 20 bold'))
    l7.place(x=200,y=400)

    cal= DateEntry(top2,width=18,bg='darkblue',fg='white',year=2004,font=('Arial 15 bold'))
    cal.place(x=300,y=400)

    l8=Label(top2,text='Address',fg='black',font=('Arial 20 bold'))
    l8.place(x=180,y=450)
    e4=Entry(top2,font=('Arial 15 bold'))
    e4.place(x=300,y=450)

    b5=Button(top2,text='UpdateRecoed',font=('Arial 11 bold'),command = UpdateRecord)
    b5.place(x=700,y=500)

    top2.mainloop ()

    
    


def Login():
    top.destroy()
    import Login


def Insert():
    k=e.get()
    k1=e1.get()
    k2=int(e2.get())
    k3=int(e3.get())
    k4=tata.get()
    format = '%m/%d/%y'   
    k5 = cal.get()
    data = datetime.datetime.strptime(k5, format)
    n = data.strftime('%Y-%m-%d')
    print(n)
    
    k6=e4.get()


    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='AK1234',db='jeetu')
    cur=db.cursor()
    p="insert into emp values('%s','%s','%s','%s','%s','%s','%s')"% (k,k1,k2,k3,k4,n,k6)
    result=cur.execute(p)
    if(result>0):
        messagebox.showinfo("result","Record Inserted successfully")
    else:
        messagebox.showinfo("result","Record not Inserted ")
    db.commit()
    e.delete(0,'end')
    e1.delete(0,'end')
    e2.delete(0,'end')
    e3.delete(0,'end')
    tata.current(0)
    e4.delete(0,'end')

def Delete():
    k=e.get()
    import pymysql as sql
    db = sql.connect(host='localhost',user='root',password='AK1234', db='jeetu')
    cur = db.cursor()
    s="delete from emp where name=%s"
    result=cur.execute(s,k)
    if(result>0):
        messagebox.showinfo("result","Record Delete successfully")
    else:
        messagebox.showinfo("result","Record not Inserted ")
    db.commit()

def Show():
  
    for  i in tv.get_children():
        tv.delete(i)
    
    k = e.get()
    import pymysql as sql
    db = sql.connect(host='localhost',user='root',password='AK1234',db='jeetu' )
    cur = db.cursor()
    s = "select * from emp"
    cur.execute(s)
    result=cur.fetchall()
    for col in result:
        name=col[0]
        lastname=col[1]
        Age=col[2]
        Contact=col[3]
        Course=col[4]
        Dob=col[5]
        Address=col[6]
        # print(name,lastname,Age,Contact,course, Dob,Address)
        tv.insert("", 'end', values=(name,lastname,Age,Contact,Course, Dob,Address))


def Select():

    for  i in tv.get_children():
        tv.delete(i)

    k = e.get()

    import pymysql as sql
    db = sql.connect(host='localhost',user='root',password='AK1234',db='jeetu' )
    cur = db.cursor()
    s = "select * from emp where name=%s"
    cur.execute(s, k)
    result=cur.fetchall()
    for col in result:
        name=col[0]
        lastname=col[1]
        Age=col[2]
        Contact=col[3]
        Course=col[4]
        Dob=col[5]
        Address=col[6]
        # print(name,lastname,Age,Contact,course, Dob,Address)
        tv.insert("", 'end', values=(name,lastname,Age,Contact,Course, Dob,Address))


homeimg=ImageTk.PhotoImage(file=r"c:\Users\HP\Pictures\ChatGPT Image Jan 8, 2026, 08_19_32 AM.png")
L=Label(top,image=homeimg)
L.pack()

tv = ttk.Treeview(top,height=15)
tv['columns']=('Name','Lastname','Age','Contact','Course','DOB','Address')
tv.column('#0', width=0, stretch=NO)

tv.column('Name', anchor=CENTER, width=90) 
tv.column('Lastname', anchor=CENTER, width=90)
tv.column('Age', anchor=CENTER, width= 90)
tv.column('Contact', anchor=CENTER, width=90)
tv.column('Course', anchor=CENTER, width=90)
tv.column('DOB', anchor=CENTER, width=90)
tv.column('Address', anchor=CENTER, width=90)


tv.heading('Name', text='Name', anchor=CENTER)
tv.heading('Lastname', text='Lastname', anchor=CENTER)
tv.heading('Age', text='Age', anchor=CENTER)
tv.heading('Contact', text='Contact', anchor=CENTER)
tv.heading('Course', text='Course', anchor=CENTER)
tv.heading('DOB', text='DOB', anchor=CENTER)
tv.heading('Address', text='Address', anchor=CENTER)

tv.place(x=550,y=150)




t=['Select','Python','ML','Sql','Datascience','Java','Fullstack']


l1=Label(top,text='Registration',fg='black',font=('Arial 25 bold'))
l1.place(x=500,y=50)

l2=Label(top,text='Name',fg='black',font=('Arial 20 bold'))
l2.place(x=200,y=150)
e=Entry(top,font=('Arial 15 bold'))
e.place(x=300,y=150)


l3=Label(top,text='LastName',fg='black',font=('Arial 20 bold'))
l3.place(x=160,y=200)
e1=Entry(top,font=('Arial 15 bold'))
e1.place(x=300,y=200)


l4=Label(top,text='Age',fg='black',font=('Arial 20 bold'))
l4.place(x=200,y=250)
e2=Entry(top,font=('Arial 15 bold'))
e2.place(x=300,y=250)

l5=Label(top,text='Contact',fg='black',font=('Arial 20 bold'))
l5.place(x=180,y=300)
e3=Entry(top,font=('Arial 15 bold'))
e3.place(x=300,y=300)

l6=Label(top,text='Course',fg='black',font=('Arial 20 bold'))
l6.place(x=170,y=350)

tata=ttk.Combobox(top, value=t, font=('Arial 15 bold') ,width=18)
tata.place(x=300,y=350)

l7=Label(top,text='DOB',fg='black',font=('Arial 20 bold'))
l7.place(x=200,y=400)

cal= DateEntry(top,width=18,bg='darkblue',fg='white',year=2004,font=('Arial 15 bold'))
cal.place(x=300,y=400)

l8=Label(top,text='Address',fg='black',font=('Arial 20 bold'))
l8.place(x=180,y=450)
e4=Entry(top,font=('Arial 15 bold'))
e4.place(x=300,y=450)


b=Button(top,text='Submit',font=('Arial 11 bold'),command=Insert)
b.place(x=300,y=500)

b1=Button(top,text='Delete',font=('Arial 11 bold'),command=Delete)
b1.place(x=380,y=500)

b2=Button(top,text='Select',font=('Arial 11 bold'),command=Select)
b2.place(x=460,y=500)

b3=Button(top,text='Show',font=('Arial 11 bold'),command=Show)
b3.place(x=540,y=500)

b4=Button(top,text='Login',font=('Arial 11 bold'),command = Login)
b4.place(x=620,y=500)

b5=Button(top,text='Update',font=('Arial 11 bold'),command = UpdateForm)
b5.place(x=700,y=500)

top.config(bg='black')
top.mainloop()




