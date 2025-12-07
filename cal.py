#My first completed project The first project I completed in the Python language was a calculator that only performed addition#
#le premier projet pour moi dans python#


from tkinter import*
root=Tk()
root.title("calcule")
root.geometry("300x400")
root.resizable(False,False)
root.configure(bg="black")
c=Entry(root,width=30,bd=10,bg="lightgrey",font="Arial 19")
c.pack()
def chick(number):
    c.insert(index=32,string=number)
def clear():
    c.delete(0,END)
def _add():
    c.insert(index=32,string='+')
def _equal():
    result=eval(c.get())
    c.delete(0,END)
    c.insert(index=32,string=result)
btn7=Button(root,text="7",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(7))
btn7.place(x=10,y=60)
btn8=Button(root,text="8",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(8))
btn8.place(x=85,y=60)
btn9=Button(root,text="9",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(9))
btn9.place(x=160,y=60)
btn4=Button(root,text="4",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(4))
btn4.place(x=10,y=145)
btn5=Button(root,text="5",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(5))
btn5.place(x=85,y=145)
btn6=Button(root,text="6",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(6))
btn6.place(x=160,y=145)
btn1=Button(root,text="1",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(1))
btn1.place(x=10,y=230)
btn2=Button(root,text="2",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(2))
btn2.place(x=85,y=230)
btn3=Button(root,text="3",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(3))
btn3.place(x=160,y=230)
btn0=Button(root,text="0",font="Arial 19 bold",bg="grey",bd=10,padx=10,pady=5,command=lambda:chick(0))
btn0.place(x=10,y=320)
btnc=Button(root,text="c",font="Arial 19 bold",width=8,height=1,bd=10,bg="crimson",command= clear)
btnc.place(x=85,y=320)
btn_equal=Button(root,text="=",font="Arial 19 bold",height=4,bd=10,bg="khaki",command=_equal)
btn_equal.place(x=235,y=238)
btn_add=Button(root,text="+",font="Arial 19 bold",height=4,bd=10,bg="skyBlue",command=_add)
btn_add.place(x=235,y=60)
root.mainloop()