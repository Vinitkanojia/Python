#  Real-World Case Study

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=E-commerce_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# Insert records
customers=[
    (1,'Karan bhadra','Surat'),
    (2,'Nikhil Sharma','Vapi'),
    (3,'Saurabh Tandel','Ahmedabad'),
    (4,'Sahil Patel','Mumbai'),
    (5,'Amit Patil','Delhi')
]

orders=[
    (1, 1, '2026-01-10', 25000),
    (2, 1, '2026-02-15', 30000),
    (3, 2, '2026-01-20', 15000),
    (4, 3, '2026-02-25', 60000),
    (5, 4, '2026-03-05', 10000)
]

products=[
    (1, 'Laptop', 50000),
    (2, 'Mobile', 20000),
    (3, 'Keyboard', 2000),
    (4, 'Mouse', 1000)
]

order_items=[
    (1, 1, 1),
    (1, 2, 2),
    (2, 1, 1),
    (3, 2, 3),
    (4, 1, 1),
    (4, 3, 5),
    (5, 4, 10)
]

cur.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers)
cur.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders)
cur.executemany("INSERT INTO products VALUES (?, ?, ?)", products)
cur.executemany("INSERT INTO order_items VALUES (?, ?, ?)", order_items)

con.commit()

# TASKS
# 1. Total orders per customer.
print("----Total orders per customer----")
cur.execute("""
SELECT c.name, COUNT(o.order_id) AS total_orders
FROM customers c LEFT JOIN orders o ON c.cust_id = o.cust_id
GROUP BY c.cust_id,c.name
""")
for row in cur.fetchall():
    print(row)

# 2. customers who never placed an orders.
print("----Customers who never placed an orders----")
cur.execute("""
SELECT c.name FROM customers c LEFT JOIN orders o
ON c.cust_id = o.cust_id
WHERE o.order_id IS NULL
""")
for row in cur.fetchall():
    print(row)

# 3. Highest selling products
print("----Highest selling products----")
cur.execute("""
SELECT p.pro_name, SUM(oi.quantity) AS total_sold
FROM products p JOIN order_items oi ON p.pro_id = oi.pro_id
GROUP BY p.pro_id,p.pro_name
ORDER BY total_sold DESC TOP 1
""")
for row in cur.fetchall():
    print(row)

# 4. Monthly sales report
print("----monthly sales report----")
cur.execute("""
SELECT strftime('%Y-%m', order_date) AS month,
SUM(amount) AS total_sales
FROM orders
GROUP BY month
ORDER BY month
""")
for row in cur.fetchall():
    print(row)

# 5. Cstomers with total purchase>50000.
print("----Customers with total purchase>50000----")
cur.execute("""
SELECT c.name, SUM(o.amount) AS total_purchase
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
HAVING SUM(o.amount) > 50000
""")
for row in cur.fetchall():
    print(row)

# 6. Top 3 cities by revenue.
print("----Top 3 cities by revenue----")
cur.execute("""
SELECT c.city, SUM(o.amount) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY revenue DESC
TOP 3
""")
for row in cur.fetchall():
    print(row)

con.close()