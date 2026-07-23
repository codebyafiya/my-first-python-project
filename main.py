import tkinter as tk

# Button click function

def click(number):
    current= entry.get()
    entry.delete(0,tk.END)
    entry.insert(0,current+ str(number))

# clear function
def clear():
    entry.delete(0, tk.END)

# calculation function
def calculation():
    try:
        result= eval(entry.get())
        entry.delete(0,tk.END)
        entry.insert(0,result)
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Error")
        
# Main window

root=tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(True,True)

# Display

entry= tk.Entry(
    root,
    font=("Arial", 20),
    justify="right"
    )
entry.grid(row=0,column=0,columnspan=4,padx=10,pady=10)

# Row 1

button7= tk.Button(root,text="7", width=5,height=2,command=lambda:click(7))
button7.grid(row=1,column=0)

button8= tk.Button(root,text="8", width=5,height=2,command=lambda:click(8))
button8.grid(row=1,column=1)

button9= tk.Button(root,text="9", width=5,height=2,command=lambda:click(9))
button9.grid(row=1,column=2)

buttonPlus= tk.Button(root,text="+", width=5,height=2,command=lambda:click("+"))
buttonPlus.grid(row=1,column=3)

# Row 2

button4= tk.Button(root,text="4", width=5,height=2,command=lambda:click(4))
button4.grid(row=2,column=0)

button5= tk.Button(root,text="5", width=5,height=2,command=lambda:click(5))
button5.grid(row=2,column=1)

button6= tk.Button(root,text="6", width=5,height=2,command=lambda:click(6))
button6.grid(row=2,column=2)

buttonMinus= tk.Button(root,text="-", width=5,height=2,command=lambda:click("-"))
buttonMinus.grid(row=2,column=3)

# Row 3

button1= tk.Button(root,text="1", width=5,height=2,command=lambda:click(1))
button1.grid(row=3,column=0)

button2= tk.Button(root,text="2", width=5,height=2,command=lambda:click(2))
button2.grid(row=3,column=1)

button3= tk.Button(root,text="3", width=5,height=2,command=lambda:click(3))
button3.grid(row=3,column=2)

buttonMultiply = tk.Button(root,text="*", width=5,height=2,command=lambda:click("*"))
buttonMultiply.grid(row=3,column=3)

# Row

buttonC= tk.Button(root,text="C", width=5,height=2,command=clear)
buttonC.grid(row=4,column=0)

button0= tk.Button(root,text="0", width=5,height=2,command=lambda:click(0))
button0.grid(row=4,column=1)

buttonEqual = tk.Button(root,text="=", width=5,height=2,command=calculation)
buttonEqual.grid(row=4,column=2)

buttonDivide = tk.Button(root,text="/", width=5,height=2,command=lambda:click("/"))
buttonDivide.grid(row=4,column=3)

root.mainloop()