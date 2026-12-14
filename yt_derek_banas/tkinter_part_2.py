from tkinter import *
from tkinter import messagebox
from tkinter import ttk

def get_data(event=None):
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
getDataButton.pack(side=LEFT)

def open_message_box():
    messagebox.showwarning(
        "Event Triggered",
        "Button Clicked"
    )
'''root = Tk()
root.geometry("400x400+300+300")
root.resizable(width=False,height=False)
frame=Frame(root)
style = ttk.Style()
style.configure("TButton",background="midnight blue",font="Times 20 bold italic",padding=20)
print(ttk.Style().theme_names())
print(style.lookup("TButton","font"))
print(style.lookup("TButton","foreground"))
print(style.lookup("TButton","padding"))
ttk.Style().theme_use("clam")
theButton = ttk.Button(frame,text="Important Button",command=open_message_box)

theButton["state"] = "disabled"
theButton["state"] = "normal"
theButton.pack()
frame.pack()
root.mainloop() '''

def quit_app():
    root.quit()

def show_about(event=None):
    messagebox.showwarning("About","This awesome program was made in 2016")

root = Tk()
the_menu = Menu(root)
# ----- File Menu -----
file_menu = Menu(the_menu,tearoff=0)
file_menu.add_command(label="Open")
file_menu.add_command(label="Save")
file_menu.add_separator()
file_menu.add_command(label="Quit",command=quit_app)
the_menu.add_cascade(label="File",menu=file_menu)
root.configure(menu=the_menu)

# ----- Font Menu -----
text_font = StringVar()
text_font.set("Times New Roman")
def change_font(event=None):
    print("Font Picked: ",text_font.get())

font_menu = Menu(the_menu,tearoff=0)
font_menu.add_radiobutton(label="Times",variable=text_font,command=change_font)
font_menu.add_radiobutton(label="Courier",variable=text_font,command=change_font)
font_menu.add_radiobutton(label="Ariel",variable=text_font,command=change_font)

# ------ View Menu -----
view_menu = Menu(the_menu,tearoff=0)
lineNumbers = IntVar()
lineNumbers.set(1)
view_menu.add_checkbutton(label="Line Numbers",variable=lineNumbers)
view_menu.add_cascade(label="Fonts",menu=font_menu)
the_menu.add_cascade(label="View",menu=view_menu)

# ----- Help Menu -----
help_menu = Menu(the_menu,tearoff=0)
help_menu.add_command(label="About",accelerator="command-H",command=show_about)
the_menu.add_cascade(label="Help",menu=help_menu)
root.bind("<Control-a>",show_about)
root.bind("<Control-A>",show_about)
root.mainloop()