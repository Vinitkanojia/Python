# SQL Coding Test

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=sqlcode_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# insert records
cur.execute("""
INSERT INTO employe  VALUES
    (101,'Amit',  50000, DATEADD(YEAR,  -2, GETDATE())),
    (102,'Priya', 70000, DATEADD(MONTH, -3, GETDATE())),
    (103,'Rahul', 90000, DATEADD(YEAR,  -1, GETDATE())),
    (104,'Sneha', 70000, DATEADD(MONTH, -1, GETDATE())),
    (105,'Karan', 60000, DATEADD(MONTH, -8, GETDATE()))
""")

cur.execute("""
INSERT INTO students  VALUES
    (1,'Asha', 'asha@x.com'), 
    (2,'Asha', 'asha@x.com'),
    (3,'Ravi', 'ravi@x.com'),
   (4,'Asha', 'asha@x.com'), 
    (5,'Meena', 'meena@x.com')
""")

cur.execute("""
INSERT INTO sample VALUES (1, 'Pen'), 
(2, 'Book'), 
(3, 'Bag')
""")

cur.execute("""
INSERT INTO sample2 VALUES (2, 'Book'), 
(3, 'Bag'), 
(4, 'Box')
""")


# Nth highest salary.
n = 2
print(f"---- Highest salary number {n} ----")
cur.execute("""
SELECT DISTINCT salary
FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
      FROM employe) AS t
WHERE rnk = ?
""", n)
row = cur.fetchone()
if row:
    print(row[0])
else:
    print("Salary not found")

# Remove duplicate records
print("---- After removing duplicates ----")
cur.execute("""
DELETE FROM students
WHERE stu_id NOT IN (SELECT MIN(stu_id) FROM students GROUP BY name, email)
""")
con.commit()
cur.execute("SELECT * FROM students")
for row in cur.fetchall():
    print(row)

# Records common to two tables
print("---- Common records ----")
cur.execute("""
SELECT sam_id, name FROM sample
INTERSECT
SELECT sam_id, name FROM sample2
""")
for row in cur.fetchall():
    print(row)

# 4. Employees hired in last 6 months
print("---- Hired in last 6 months ----")
cur.execute("""
SELECT name, CONVERT(VARCHAR(10), hire_date, 23) AS hire_date
FROM employe
WHERE hire_date BETWEEN DATEADD(MONTH, -6, CAST(GETDATE() AS DATE))
                    AND CAST(GETDATE() AS DATE)
ORDER BY hire_date DESC
""")
for row in cur.fetchall():
    print(row)

#5 Continuous duplicate values
print("---- Continuous duplicate values (value, times) ----")
cur.execute("""
WITH numbered AS (
    SELECT id, value,
           ROW_NUMBER() OVER (ORDER BY id)
         - ROW_NUMBER() OVER (PARTITION BY value ORDER BY id) AS grp
    FROM log2
)
SELECT value, COUNT(*) AS times
FROM numbered
GROUP BY value, grp
HAVING COUNT(*) >= 2
ORDER BY MIN(id)
""")
for row in cur.fetchall():
    print(row)

con.close()


