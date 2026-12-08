import sqlite3,os

def printDB():
    try:
        result = the_cursor.execute("SELECT ID, FName, LName, Age, Address, Salary, HireDate FROM EMPLOYEES")
        for row in result:
            print("ID: ", row[0])
            print("FName: ", row[1])
            print("LName: ", row[2])
            print("Age: ", row[3])
            print("Address: ", row[4])
            print("Salary: ", row[5])
            print("HireDate: ", row[6])
    except sqlite3.OperationalError:
        print("The table does not exist")
    except:
        print("Could not retrieve data from database")

db_conn = sqlite3.connect('test.db')
print("Database Created")
the_cursor = db_conn.cursor()
db_conn.execute("DROP TABLE IF EXISTS EMPLOYEES")
db_conn.commit()
try:
    db_conn.execute("CREATE TABLE EMPLOYEES("
                    "ID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, "
                    "FName TEXT NOT NULL, "
                    "LName TEXT,"
                    "AGE INTEGER NOT NULL,"
                    "Address TEXT,"
                    "SALARY REAL,"
                    "HireDate TEXT);")
    db_conn.commit()
except sqlite3.OperationalError:
    print("Table could not be created")

print("Table Created Successfully")
db_conn.execute("INSERT INTO EMPLOYEES(FName,LName,AGE,Address,SALARY,HireDate) VALUES('Derek','Banas',41,'123 Main St',500000,date('now'))")
db_conn.commit()
printDB()
try:
    db_conn.execute("UPDATE EMPLOYEES SET Address = '111 Secondary St' WHERE ID=1")
    db_conn.commit()
except sqlite3.OperationalError:
    print("The table could not be updated")
printDB()
'''
try:
    db_conn.execute("DELETE FROM EMPLOYEES WHERE ID = 1")
    db_conn.commit()
except sqlite3.OperationalError:
    print("The table could not be updated")
printDB()
db_conn.rollback()'''
try:
    db_conn.execute("ALTER TABLE EMPLOYEES ADD COLUMN 'Image' Blob DEFAULT NULL")
    db_conn.commit()
except sqlite3.OperationalError:
    print("The table could not be updated")
the_cursor.execute("PRAGMA table_info(EMPLOYEES)")
rowNames = [nameTuple[1] for nameTuple in the_cursor.fetchall()]
print(rowNames)
the_cursor.execute("SELECT COUNT(*) FROM EMPLOYEES")
numOfRows = the_cursor.fetchall()
print("Total Rows:",numOfRows[0][0])
the_cursor.execute("SELECT SQLITE_VERSION()")
print("SQLITE3 Version:",the_cursor.fetchone()[0])
with db_conn:
    db_conn.row_factory = sqlite3.Row
    the_cursor = db_conn.cursor()
    the_cursor.execute("SELECT * FROM EMPLOYEES")
    rows = the_cursor.fetchall()

    for row in rows:
        print("{} {}".format(row["FName"], row["LName"]))
with open('dump.sql','w') as f:
    for line in db_conn.iterdump():
        f.write("%s\n" %line)
db_conn.close()
print("Database Closed")