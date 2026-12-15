from tkinter import *

# Calculator function
def click(event):
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = eval(scvalue.get())
            scvalue.set(result)
        except:
            scvalue.set("Error")

    elif text == "C":
        scvalue.set("")

    else:
        scvalue.set(scvalue.get() + text)


# Main window
root = Tk()
root.geometry("400x550")
root.title("Simple Calculator")

# Display
scvalue = StringVar()

screen = Entry(
    root,
    textvariable=scvalue,
    font="lucida 25 bold"
)
screen.pack(fill=X, ipadx=5, pady=8, padx=8)


# Buttons
buttons = [
    ["9", "8", "7"],
    ["6", "5", "4"],
    ["3", "2", "1"],
    ["C", "+", "-"],
    ["*", "/", "%"],
    ["0", ".", "="]
]


# Create buttons
for row in buttons:
    frame = Frame(root, bg="grey")
    frame.pack()

    for button_text in row:
        button = Button(
            frame,
            text=button_text,
            padx=15,
            pady=10,
            font="lucida 20 bold"
        )
        button.pack(side=LEFT, padx=8, pady=3)
        button.bind("<Button-1>", click)


root.mainloop()