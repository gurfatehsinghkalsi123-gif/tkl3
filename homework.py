from tkinter import *


root = Tk()
root.title("Inches to Centimeters")
root.geometry("300x200")


def convert():
    try:
        inches = float(entry.get())
        cm = inches * 2.54
        result_label.config(text=f"Length in cm: {cm}")
    except ValueError:
        result_label.config(text="Please enter a valid number")


Label(root, text="Enter length in inches:").pack(pady=10)


entry = Entry(root)
entry.pack()


Button(root, text="Convert", command=convert).pack(pady=10)


result_label = Label(root, text="")
result_label.pack()


root.mainloop()
