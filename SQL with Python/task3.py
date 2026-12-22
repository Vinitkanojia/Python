#  JOINS

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=company_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# Insert the records.
cur.execute("""
INSERT INTO departments VALUES
(1, 'HR'),
(2, 'IT'),
(3, 'Finance'),
(4, 'Marketing')
""")

cur.execute("""
INSERT INTO employees VALUES
(101, 'Amit',    1,    60000),
(102, 'Saurabh', 1,    55000),
(103, 'Rahul',   1,    45000),
(104, 'Sneha',   2,    40000),
(105, 'Vikram',  3,    70000),
(106, 'Neha',    3,    52000),
(107, 'Karan',   2,    48000),
(108, 'Anjali',  NULL, 30000),
(109, 'Rohit',   NULL, 35000)
""")

con.commit()
print("Records inserted successfully")

# TASKS

# 1. Display employee name with department name.
print("----employee name with department name----")
cur.execute("""SELECT e.emp_name, d.dept_name FROM employees e INNER JOIN departments d ON e.dept_id=d.dept_id""")
for row in cur.fetchall():
    print(row)

# 2.Display employees earning more than 50,000.
print("----employees earning more than 50,000----")
cur.execute("""SELECT emp_name,salary FROM employees WHERE salary>50000""")
for row in cur.fetchall():
    print(row)

# 3.Display departments-wise total salary.
print("----departments-wise total salary----")
cur.execute("""SELECT d.dept_name, SUM(e.salary) FROM employees e INNER JOIN departments d ON e.dept_id=d.dept_id GROUP BY d.dept_name""")
for row in cur.fetchall():
    print(row)

# 4. Display department with more than 2 employees.
print("----depatments with more than 2 employees----")
cur.execute("""SELECT d.dept_name, COUNT(e.emp_id) FROM employees e INNER JOIN departments d ON d.dept_id=e.dept_id GROUP BY d.dept_name HAVING COUNT(e.emp_id)>2""")
for row in cur.fetchall():
    print(row)

# 5. Display employees without a department.
print("----employees without a department----")
cur.execute("""SELECT e.emp_name,e.salary FROM employees e LEFT JOIN departments d ON e.dept_id=d.dept_id WHERE d.dept_id IS NULL""")
for row in cur.fetchall():
    print(row)


cur.close()
con.close()