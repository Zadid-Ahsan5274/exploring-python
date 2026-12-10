from tkinter import *
from tkinter import messagebox
from tkinter import ttk

'''def get_data(event=None):
    print("String: ",strVar.get())
    print("Integer: ", intVar.get())
    print("Double: ", dblVar.get())
    print("Boolean: ", boolVar.get())

def bind_button(event=None):
    if boolVar.get():
        getDataButton.unbind("<Button-1>")
    else:
        getDataButton.bind("<Button-1>",get_data)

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
getDataButton.pack(side=LEFT)'''

def open_message_box():
    messagebox.showwarning(
        "Event Triggered",
        "Button Clicked"
    )
root = Tk()
root.geometry("400x400+300+300")
root.resizable(width=False,height=False)
frame=Frame(root)
style = ttk.Style()
style.configure("TButton",background="midnight blue",font="Times 20 bold italic",padding=20)
print(ttk.Style().theme_names())
print(style.lookup("TButton","font"))
print(style.lookup("TButton","foreground"))
print(style.lookup("TButton","padding"))
theButton = ttk.Button(frame,text="Important Button",command=open_message_box)

theButton["state"] = "disabled"
theButton["state"] = "normal"
theButton.pack()
frame.pack()
root.mainloop()