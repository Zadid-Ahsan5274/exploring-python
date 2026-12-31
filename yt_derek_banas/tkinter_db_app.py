from tkinter import *
from tkinter import ttk
import sqlite3

class StudentDB:
    # Class fields
    db_connection = 0
    the_cursor = 0
    current_student = 0

    def setup_db(self):
        # Open or Create database connection
        self.db_connection = sqlite3.connect("student.db")
        # Create Cursor
        self.the_cursor = self.db_connection.cursor()
        try:
            # Create the table if it does not exist
            self.db_connection.execute("CREATE TABLE IF NOT EXISTS STUDENTS(ID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,FName TEXT NOT NULL, LName TEXT NOT NULL);")
            self.db_connection.commit()
        except sqlite3.OperationalError:
            print("ERROR: Table not created")

        # Insert data into the database
        self.db_connection.execute("INSERT INTO STUDENTS(ID,FName,LName) "+"VALUES ('"+self.fn_entry_value.get()+"','"+self.ln_entry_value.get()+"')")

        # Clear entry boxes
        self.fn_entry.delete(0,"end")
        self.ln_entry.delete(0,"end")

    def submit_student(self):
        print("Submit Student")
    def update_listbox(self):
        # Delete items in list box
        self.list_box.delete(0,"end")

        # Get students from the DB
        try:
            result = self.the_cursor.execute("SELECT ID, FName, LName FROM STUDENTS")
            for row in result:
                student_id = row[0]
                student_fname = row[1]
                student_lname = row[2]
            self.list_box.insert(student_id,student_fname + " "+student_lname)
        except sqlite3.OperationalError:
            print("The table does not exist")
        except:
            print("Could not retrieve data from the database")

    def load_student(self,event=None):
        # Get index selected which is the student id

        # Store the current student index

        # Retrieve student list from the db

        # Set the student names in the entities



    def update_student(self):
        print("Update Student")

    def __init__(self,root):
        root.title("Student Database")
        root.geometry("300x350")

        # ----- First row -----
        fnLabel = Label(root,text = "First Name")
        fnLabel.grid(row=0,column=0,padx=10,pady=10,sticky=W)
        self.fn_entry_value = StringVar(root,value="")
        self.fn_entry = ttk.Entry(root,textvariable=self.fn_entry_value)
        self.fn_entry.grid(row=0,column=1,padx=10,pady=10,sticky=W)

        # ----- Second row -----
        lnLabel = Label(root, text="Last Name")
        lnLabel.grid(row=1, column=0, padx=10, pady=10, sticky=W)
        self.ln_entry_value = StringVar(root, value="")
        self.ln_entry = ttk.Entry(root, textvariable=self.ln_entry_value)
        self.ln_entry.grid(row=1, column=1, padx=10, pady=10, sticky=W)

        # ----- Third row -----
        self.submit_button = Button(root,text="Submit",command=lambda:self.submit_student())
        self.submit_button.grid(row=2,column=0,padx=10,pady=10,sticky=W)

        self.update_button = Button(root, text="Update", command=lambda: self.update_student())
        self.update_button.grid(row=2, column=1, padx=10, pady=10, sticky=W)

        # ----- Fourth row -----
        scrollbar = Scrollbar(root)
        self.list_box = Listbox(root)
        self.list_box.bind('<<ListboxSelect>>',self.load_student())
        self.list_box.insert(1,"Students Here")
        self.list_box.grid(row=3,column=0,columnspan=40,padx=10,pady=10,sticky=W+E)
        self.setup_db()
        self.update_listbox()
root = Tk()
student = StudentDB(root)
root.mainloop()
