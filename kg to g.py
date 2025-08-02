from tkinter import*
from tkinter.ttk import*
import tkinter.font as f

root = Tk()
root.geometry("500x500")
root.title("Gram Coverter")
root.config(background = "pink")

def gram_kilogram():
    grams = int(gram_box.get())
    gkilograms = (grams / 1000)
    ganswer.config(text=str(gkilograms))

heading = Label(root, text = "Grams to Kilograms converter", font = f.Font(size = 20))
heading.pack()
label1 = Label(root, text = "Enter grams: ")
label1.place(x = 105, y = 75)

gram_box = Entry(root, width = 30)
gram_box.place(x = 105, y = 110)
ganswer = Label(root, text = "Enter grams: ")
ganswer.place(x=150, y=200)

convert = Button(root,text = "Convert", command =  gram_kilogram)
convert.place(x=150, y=150)

root.mainloop()
