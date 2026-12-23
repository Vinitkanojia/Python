#  Constraints & Schema Design

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=user;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

#cur.execute("CREATE INDEX  idx_users_email ON users(email_id)")
#print("Index Created Successfully!")

# insert records
#cur.execute("""
#INSERT INTO users VALUES
#(1,'Amit','amit12@gmail.com','amit123'),
#(2,'Karan','karan13@gmail.com','karan123'),
#(3,'Nikhil','nikhil14@gmail.com','nik123'),
#(4,'Manthan','manthan15@gmail.com','manthan123')
#""")

#cur.execute("""
#INSERT INTO orders VALUES
#(1,1,'laptop',1000),
#(2,2,'Mobile',2000),
#(3,3,'Led TV',3000),
#(4,4,'AC',4000)
#""")

#con.commit()
#print("User Records Inserted Successfully!")

# CREATE VIEW for User order summary
cur.execute("""
CREATE VIEW user_order_summary AS
SELECT
    users.user_id,
    users.name,
    users.email_id,
    COUNT(orders.order_id) AS total_orders,
    ISNULL(SUM(orders.amount), 0) AS total_amount
FROM users
LEFT JOIN orders
ON users.user_id = orders.user_id
GROUP BY
    users.user_id,
    users.name,
    users.email_id
 """)

# Display user order Summary
cur.execute("SELECT * FROM user_order_summary")
print("User Order Summary :")
for row in cur.fetchall():
    print(row)

con.close()    


