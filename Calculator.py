from tkinter import *

root=Tk()
root.geometry("650x700")
root.title("Calculator")

#this function is to make the buttons clickable, perform the calculaton and handle errors
def click(event):
    global scvalue
    text=event.widget.cget("text")
    if text=="=":
        try:
          value=eval(screen.get())
        except ZeroDivisionError:
          value="Can't divide by 0"
        except Exception:
            value="Error"
        scvalue.set(value)
    elif text=="C":
        scvalue.set("")
    elif text=="⌫":                    
        current = scvalue.get()       
        if current == "Error" or current == "Can't divide by 0": 
            scvalue.set("")            
        else:                        
            scvalue.set(current[:-1])
    else:
        if scvalue.get() == "Error" or scvalue.get() == "Can't divide by 0":
            scvalue.set("")
        scvalue.set(scvalue.get()+text)


# input field
scvalue=StringVar()
scvalue.set("")
screen=Entry(root, textvar=scvalue, font="Dubai 40 bold", width=35, readonlybackground="white", bd=0, relief="flat", state="readonly", justify="right")
screen.pack(ipadx=8, pady=10, padx=10)
# frame for contains all buttons
frame=Frame(root)

# Buttons
button_values={"padx":5, "pady":5, "width":5, "height":2, "bg":"white", "fg":"black", "font":"Dubai 20 bold"}
operator_values={"padx":5, "pady":5, "width":5, "height":2, "bg":"white", "fg":"#FF3B30", "font":"Dubai 20 bold"}

# ROW 1
btn_9=Button(frame, text="9", **button_values)
btn_9.grid(row=0, column=0, padx=5, pady=5)
btn_9.bind("<Button-1>", click)

btn_8=Button(frame, text="8", **button_values)
btn_8.grid(row=0, column=1, padx=5, pady=5)
btn_8.bind("<Button-1>", click)

btn_7=Button(frame, text="7", **button_values)
btn_7.grid(row=0, column=2, padx=5, pady=5)
btn_7.bind("<Button-1>", click)

btn_addition=Button(frame, text="+", **operator_values)
btn_addition.grid(row=0, column=3, padx=5, pady=5)
btn_addition.bind("<Button-1>", click)

btn_substraction=Button(frame, text="-", **operator_values)
btn_substraction.grid(row=0, column=4, padx=5, pady=5)
btn_substraction.bind("<Button-1>", click)

btn_backspace=Button(frame, text="⌫", **operator_values)
btn_backspace.grid(row=0, column=5, padx=5, pady=5)
btn_backspace.bind("<Button-1>", click)

# ROW 2
btn_6=Button(frame, text="6", **button_values)
btn_6.grid(row=1, column=0, padx=5, pady=5)
btn_6.bind("<Button-1>", click)

btn_5=Button(frame, text="5", **button_values)
btn_5.grid(row=1, column=1, padx=5, pady=5)
btn_5.bind("<Button-1>", click)

btn_4=Button(frame, text="4", **button_values)
btn_4.grid(row=1, column=2, padx=5, pady=5)
btn_4.bind("<Button-1>", click)

btn_multiplication=Button(frame, text="*", **operator_values)
btn_multiplication.grid(row=1, column=3, padx=5, pady=5)
btn_multiplication.bind("<Button-1>", click)

btn_division=Button(frame, text="/", **operator_values)
btn_division.grid(row=1, column=4, padx=5, pady=5)
btn_division.bind("<Button-1>", click)


# ROW 3
btn_3=Button(frame, text="3", **button_values)
btn_3.grid(row=2, column=0, padx=5, pady=5)
btn_3.bind("<Button-1>", click)

btn_2=Button(frame, text="2", **button_values)
btn_2.grid(row=2, column=1, padx=5, pady=5)
btn_2.bind("<Button-1>", click)

btn_1=Button(frame, text="1", **button_values)
btn_1.grid(row=2, column=2, padx=5, pady=5)
btn_1.bind("<Button-1>", click)

btn_modulas=Button(frame, text="%", **operator_values)
btn_modulas.grid(row=2, column=3, padx=5, pady=5)
btn_modulas.bind("<Button-1>", click)

btn_exponential=Button(frame, text="**", **operator_values)
btn_exponential.grid(row=2, column=4, padx=5, pady=5)
btn_exponential.bind("<Button-1>" ,click)


# ROW 4
btn_dot=Button(frame, text=".", **button_values)
btn_dot.grid(row=3, column=0, padx=5, pady=5)
btn_dot.bind("<Button-1>", click)

btn_0=Button(frame, text="0", **button_values)
btn_0.grid(row=3, column=1, padx=5, pady=5)
btn_0.bind("<Button-1>", click)

btn_00=Button(frame, text="00", **button_values)
btn_00.grid(row=3, column=2, padx=5, pady=5)
btn_00.bind("<Button-1>", click)


btn_calculate=Button(frame, text="=", padx=5, pady=5, width=5, height=2, bg="green", fg="white", font="Dubai 20 bold")
btn_calculate.grid(row=3, column=3, padx=5, pady=5)
btn_calculate.bind("<Button-1>", click)

btn_clear=Button(frame, text="C", padx=5, pady=5, width=5, height=2, bg="red", fg="white", font="Dubai 20 bold")
btn_clear.grid(row=3, column=4, padx=5, pady=5)
btn_clear.bind("<Button-1>", click)

frame.pack()

root.mainloop()

