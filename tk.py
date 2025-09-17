import math
from linecache import clearcache
from tkinter import *
yr = Tk()
yr.title("Calculator")
yr.geometry("300x400")
yr.resizable(width=0,height=0)
yr.configure(bg="black")
las = False

def click(n):
    global las
    if las:
        cl()
        las=False
    en.insert(32,n)
def cl():
    en.delete(0,END)
en = Entry(yr,bg="lightgrey",font="Arial 21",bd=10,width=30)
en.pack()
def eq():
    global las
    s=en.get()
    re=eval(s)
    las = True
    cl()
    en.insert(32,re)
def sqr():
    global las
    w=float(en.get())
    if(w>=0):
       r=math.sqrt(float(w))
       las=True
       cl()
       en.insert(32,r)
    else:
        las=True
        cl()
        en.insert(32,"ERROR")
def ab():
    global las
    r=float(en.get())
    w=math.fabs(r)
    las = True
    cl()
    en.insert(32,w)
buab = Button(yr,bg="violet",text="abs",font="Arial 12",padx=20,pady=5,bd=10,command=lambda:ab())
buab.place(x=90,y=110)
busq = Button(yr,bg="violet",text="sqroot",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : sqr())
busq.place(x=0,y=110)
bup = Button(yr,bg="violet",text="power^",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : eq())
bup.place(x=190,y=110)
bu7 = Button(yr,bg="Grey",text="7",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('7'))
bu7.place(x=10,y=170)
bu8 = Button(yr,bg="Grey",text="8",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('8'))
bu8.place(x=70,y=170)
bu9 = Button(yr,bg="Grey",text="9",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('9'))
bu9.place(x=130,y=170)
bu4 = Button(yr,bg="Grey",text="4",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('4'))
bu4.place(x=10,y=230)
bu5 = Button(yr,bg="Grey",text="5",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('5'))
bu5.place(x=70,y=230)
bu6 = Button(yr,bg="Grey",text="6",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('6'))
bu6.place(x=130,y=230)
bu1 = Button(yr,bg="Grey",text="1",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('1'))
bu1.place(x=10,y=285)
bu1 = Button(yr,bg="Grey",text="2",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('2'))
bu1.place(x=70,y=285)
bu1 = Button(yr,bg="Grey",text="3",font="Arial 12",padx=10,pady=5,bd=10,command=lambda : click('3'))
bu1.place(x=130,y=285)
bu1 = Button(yr,bg="red",text="+",font="Arial 12",padx=10,pady=5,bd=17,command=lambda : click('+'))
bu1.place(x=10,y=340)
bu1 = Button(yr,bg="red",text="-",font="Arial 12",padx=10,pady=5,bd=17,command=lambda : click('-'))
bu1.place(x=80,y=340)
bu1 = Button(yr,bg="red",text="*",font="Arial 12",padx=10,pady=5,bd=17,command=lambda : click('*'))
bu1.place(x=150,y=340)
bu1 = Button(yr,bg="red",text="/",font="Arial 12",padx=10,pady=5,bd=17,command=lambda : click('/'))
bu1.place(x=220,y=340)
bu1 = Button(yr,bg="red",text="=",font="Arial 12",padx=23,pady=5,bd=10,command=lambda : eq())
bu1.place(x=190,y=285)
bu1 = Button(yr,bg="blue",text="del",font="Arial 12",padx=23,pady=5,bd=10,command= cl)
bu1.place(x=190,y=230)
bu0 = Button(yr,bg="Grey",text="0",font="Arial 12",padx=23,pady=5,bd=8,command=lambda : click('0'))
bu0.place(x=190,y=170)
yr.mainloop()
