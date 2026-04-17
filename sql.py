import sqlite3

#Connection to sqlite
#connection = sqlite3.connect(r"C:\Users\sonia\OneDrive\Documents\SQL LLM\student.db")
connection = sqlite3.connect("./student.db")
#Creation of a curser (object) to insert records, create table and retrieve data
cursor = connection.cursor()

#Creation of the table
table_info = """
Create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT);

"""

cursor.execute(table_info)

#Inserting some records
cursor.execute("Insert Into STUDENT values('Sheldon','Physics','A',100)")
cursor.execute("Insert Into STUDENT values('Leonard','Physics','B',85)")
cursor.execute("Insert Into STUDENT values('Raj','Astrophysics','A',90)")
cursor.execute("Insert Into STUDENT values('Howard','Engineering','B',80)")
cursor.execute("Insert Into STUDENT values('Amy','Neuroscience','A',95)")

#Displaying the data
print("The inserted records are :")
data=cursor.execute("Select * from STUDENT")
for row in data : 
    print(row)

#Close the connection
connection.commit()
connection.close()