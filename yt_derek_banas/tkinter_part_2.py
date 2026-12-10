from tkinter import *
from tkinter import messagebox

root = Tk()
strVar = StringVar()
intVar = IntVar()
dblVar = DoubleVar()
boolVar = BooleanVar()

strVar.set("Enter String")
intVar.set("Enter Integer")
dblVar.set("Enter Double")
boolVar.set(True)

strEntry = Entry(root,textvariable=strVar)
strEntry.pack(side=LEFT)

intEntry = Entry(root,textvariable=intVar)
intEntry.pack(side=LEFT)

dblEntry = Entry(root,textvariable=dblVar)
dblEntry.pack(side=LEFT)

theCheckButton = Checkbutton(root,text="Switch",textvariable=boolVar)
theCheckButton.bind("<Button-1>",bind_button)
theCheckButton.pack(side=LEFT)

getDataButton = Button(root,text="Get Data")
getDataButton.bind("<Button-1>",get_data)
getDataButton.pack(side=LEFT)