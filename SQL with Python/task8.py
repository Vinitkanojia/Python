# Query Optimization (Advanced)

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=E-commerce_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# TASKS
# 1. Add index to imporve search on orders.customer_id
print("----Create index----")
cur.execute("CREATE INDEX idx_orders_customer_id ON orders(cust_id)")
cur.execute("SELECT 1 FROM sys.indexes WHERE name='idx_orders_customer_id'")
con.commit()
print("Index created successfully")

# 2.Use exceution plan to analyze query.
print("----Exceution plan----")

cur.execute("SET SHOWPLAN_ALL ON")
cur.execute("SELECT c.name , o.amount FROM customers c JOIN orders o ON c.cust_id=o.cust_id")
for row in cur.fetchall():
    print(row)
cur.execute("SET SHOWPLAN_ALL OFF")

print("Query execution plan displayed!")

#  3 Optimize a slow JOIN query

print("----Optimized JOIN Query---")

cur.execute("""
SELECT
    c.name,
    COUNT(o.order_id) AS total_orders,
    SUM(o.amount) AS total_amount
FROM customers c
INNER JOIN orders o
ON c.cust_id = o.cust_id
GROUP BY c.cust_id, c.name
ORDER BY total_amount DESC
""")

for row in cur.fetchall():
    print(row)


# 4 Explain when index should not be used

print("-----When Index Should Not Be Used-----")

print("""
1. Small tables with very few records.
2. Tables with frequent INSERT, UPDATE and DELETE.
3. Columns having very few distinct values.
4. Queries that retrieve most of the table records.
""")

con.close()
