#  SQL Basics

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=colleges;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# insert the records
cur.execute("""
INSERT INTO students VALUES
(101,'Amit','CSE',2,85),
(102,'Karan','IT',1,60),
(103,'Nikhil','BBA',3,80),
(104,'Manthan','Bsc Math',2,70),
(105,'Sahil','BBA',3,75),
(106,'Saurabh','CSE',2,65)
""")

con.commit()
print("Student Records Inserted Successfully!")

# TASKS
# 1. Display all student records.
print("-----Student Records-----")
cur.execute("SELECT * FROM students")
print("Student Records :")
for row in cur.fetchall():
    print(row)

# 2. Display only name and department.
print("----Name and Department----")
cur.execute("SELECT name,department FROM students")
for row in cur.fetchall():
    print(row)

# 3.  Find student with marks greater than 75.
print("----Marks Greater than 75----")
cur.execute("SELECT * FROM students WHERE marks > 75")
for row in cur.fetchall():
    print(row)

# 4. Display Student from CSE department.
print("----Diplay Record CSE department----")
cur.execute("SELECT * FROM students WHERE department='CSE'")
for row in cur.fetchall():
    print(row)

# 5. Sort Students by marks(descending).
print("----student sort by marks in descending order----")
cur.execute("SELECT * FROM students ORDER BY marks DESC")
for row in cur.fetchall():
    print(row)

# 6. Display top 3 scores.
print("----Top 3 Scores----")
cur.execute("SELECT TOP 3 * FROM students ORDER BY marks DESC")
for row in cur.fetchall():
    print(row)
    

cur.close()
con.close()
