from tkinter import *

calculator = Tk()
calculator.geometry("480x450")
calculator.title("Skibbidi Calculator")

icon = PhotoImage(file="download.png")
calculator.iconphoto(False, icon)

label = Label(calculator, 
              text="                Welcome to my calculator               ",   
              font=("Arial", 15, 'bold'),
              bg="black",
              fg="white",
              bd = 10,
              relief = SUNKEN,
              padx=15,
              pady=10
              )
label.place(x=0, y=25)

current_value = "0"
pending_operator = None
stored_value = None
new_entry = False

output_text = StringVar(value=current_value)

output = Label(calculator, textvariable=output_text, font=("Arial", 20), bg="white", fg="black", bd=5, relief=SUNKEN, anchor=E)
output.place(x=10, y=90, width=460, height=50)

def update_display(value):
    output_text.set(value)


def press_digit(digit):
    global current_value, new_entry
    if new_entry or current_value == "0":
        current_value = digit
    else:
        current_value += digit
    new_entry = False
    update_display(current_value)


def set_operator(op):
    global stored_value, pending_operator, current_value, new_entry
    try:
        stored_value = float(current_value)
    except ValueError:
        stored_value = 0.0
    pending_operator = op
    new_entry = True


def calculate():
    global stored_value, pending_operator, current_value, new_entry
    if pending_operator is None:
        return
    try:
        operand = float(current_value)
    except ValueError:
        operand = 0.0

    if pending_operator == "+":
        result = stored_value + operand
    elif pending_operator == "-":
        result = stored_value - operand
    elif pending_operator == "*":
        result = stored_value * operand
    elif pending_operator == "/":
        if operand == 0:
            update_display("Error")
            current_value = "0"
            pending_operator = None
            stored_value = None
            new_entry = True
            return
        result = stored_value / operand
    else:
        return

    if float(result).is_integer():
        current_value = str(int(result))
    else:
        current_value = str(result)

    update_display(current_value)
    pending_operator = None
    stored_value = None
    new_entry = True


def clear():
    global current_value, pending_operator, stored_value, new_entry
    current_value = "0"
    pending_operator = None
    stored_value = None
    new_entry = False
    update_display(current_value)

number9 = Button(calculator, text="9", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("9"))
number9.place(x=10, y=150, width=110, height=70)
number8 = Button(calculator, text="8", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("8"))
number8.place(x=125, y=150, width=110, height=70)
number7 = Button(calculator, text="7", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("7"))
number7.place(x=240, y=150, width=110, height=70)
add = Button(calculator, text="+", font=("Arial", 20), fg="white", bg="black", command=lambda: set_operator("+"))
add.place(x=355, y=150, width=110, height=70)
number6 = Button(calculator, text="6", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("6"))
number6.place(x=10, y=225, width=110, height=70)
number5 = Button(calculator, text="5", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("5"))
number5.place(x=125, y=225, width=110, height=70)
number4 = Button(calculator, text="4", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("4"))
number4.place(x=240, y=225, width=110, height=70)
subtract = Button(calculator, text="-", font=("Arial", 20), fg="white", bg="black", command=lambda: set_operator("-"))
subtract.place(x=355, y=225, width=110, height=70)
number3 = Button(calculator, text="3", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("3"))
number3.place(x=10, y=300, width=110, height=70)
number2 = Button(calculator, text="2", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("2"))
number2.place(x=125, y=300, width=110, height=70)
number1 = Button(calculator, text="1", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("1"))
number1.place(x=240, y=300, width=110, height=70)
multiply = Button(calculator, text="*", font=("Arial", 20), fg="white", bg="black", command=lambda: set_operator("*"))
multiply.place(x=355, y=300, width=110, height=70)
number0 = Button(calculator, text="0", font=("Arial", 20), fg="white", bg="black", command=lambda: press_digit("0"))
number0.place(x=10, y=375, width=230, height=70)
equal = Button(calculator, text="=", font=("Arial", 22), fg="white", bg="black", command=calculate)
equal.place(x=240, y=375, width=110, height=70)
divide = Button(calculator, text="÷", font=("Arial", 20), fg="white", bg="black", command=lambda: set_operator("/"))
divide.place(x=355, y=375, width=110, height=70)
calculator.mainloop() 