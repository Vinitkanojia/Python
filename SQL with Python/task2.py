#  Functions & Aggergation 

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=colleges;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# TASKS

# 1.Count total no. of students.
print("----Total number of students----")
cur.execute("SELECT COUNT(*) FROM students")
print(cur.fetchone()[0])

# 2. Find average marks of students.
print("----Average marks of Students----")
cur.execute(" SELECT ROUND(AVG(marks), 2) AS average_marks FROM students") 
print(cur.fetchone()[0])

# 3. Find Highest and Lowest marks.
print("----Highest and Lowest marks----")
cur.execute(" SELECT MIN(marks) AS lowest_marks, MAX(marks) AS highest_marks FROM students") 
print(cur.fetchone())

# 4. Find department-wise average marks.
print("----Department-wise average marks----")
cur.execute("SELECT department, ROUND(AVG(marks*1.0), 2) AS average_marks FROM students GROUP BY department")
for row in cur.fetchall():
    print(row)

# 5. Display departments where average marks > 70.
print("----Departments where average marks > 70----")
cur.execute("SELECT department, ROUND(AVG(marks*1.0), 2) AS avg_marks FROM students GROUP BY department HAVING AVG(marks) > 70")
for row in cur.fetchall():
    print(row)



cur.close()
con.close()