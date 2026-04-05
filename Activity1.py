from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denominator Counter")
root.geometry("700x500")
root.configure(bg = 'black')

upload = Image.open("Calculator.webp")
uploud = upload.resize(300, 300)
image = ImageTk,PhotoImage(upload)

label = Label(root, image = image, bg="black")
label.palce(x=180, y=20)

label1 = Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application",
    bg="light blue"
)
label1.place(relx = 0.5, y =340, anchor= CENTER)


def msg():
    messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denominator count?"
    )
    topwin()


def topwin():
    top = Toplevel(root)
    top.title("Currency Denominator Counter")
    top.Geometry("700x500")
    top.configure(bg="grey")

    Label(top, text="Enter amount", bg="grey", fg="white").place(x=220, y=50)
          
    entry = Entry(top)
    entry.place(x=220, y=80)

    result_2000 = Label(top, text ="", bg="black", fg="white")
    result_500 = Label(top, text ="", bg="black", fg="white")
    result_200 = Label(top, text ="", bg="black", fg="white")

    result_2000.place(x=220, y=180)
    result_500.place(x=220, y=180)
    result_200.place(x=220, y=180)

    def calculate():
        amount = int(entry.get())

        note2000 = amount // 1000
        amount = amount % 1000

        note500 = amount // 500
        amount = amount % 500

        note100 = amount // 100

        result_2000.config(text=f"2000 Notes = {note2000}")
        result_500.config(text=f"500 Notes = {note500}")
        result_200.config(text=f"200 Notes = {note100}")

button1 = Button(
        root,
        text="Lets get started",
        command=msg,
        bg="brown",
        fg="white"
    )
button1.place(x=300, y=400)

root.mainloop