#  SubQueries

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=company_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# TASKS

# 1. Find employees earning more than average salary.
print("----Employees earning more than average sakary----")
cur.execute("SELECT emp_name,salary FROM employees WHERE salary > (SELECT AVG(salary*1.0) FROM employees)")
print(cur.fetchall())

# 2. Find department with highest total salary.
print("----departments with highest total salary----")
cur.execute("SELECT d.dept_name,SUM(e.salary) AS total_salary FROM employees e INNER JOIN departments d On e.dept_id=d.dept_id GROUP BY d.dept_name HAVING SUM(e.salary)=(SELECT MAX(dept_total) FROM (SELECT SUM(e.salary) AS dept_total FROM employees WHERE dept_id IS NOT NULL GROUP BY dept_id)AS t)")
print(cur.fetchall())

# 3.Display employee with second highest salary.
print("----employee with second highest salary----")
cur.execute("SELECT emp_name,salary FROM employees WHERE salary=(SELECT MAX(salary) FROM employees WHERE salary <(SELECT MAX(salary) FROM employees))")
print(cur.fetchall())

# 4.Display employees working in same department as "Amit".
print("----employees working in same department as 'Amit' ")
cur.execute("SELECT emp_name,dept_id FROM employees WHERE dept_id=(SELECT dept_id FROM employees WHERE emp_name='Amit')AND emp_name<>'Amit'")
print(cur.fetchall())

cur.close()
con.close()