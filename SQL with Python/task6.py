#  Transanctions  & safety

import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=bank_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# Insert records
cur.execute("""
INSERT INTO account VALUES
(102345,'Aman Mishra',50000),
(102346,'Amit Patel',40000),
(102347,'Manav Katriya',60000),
(102348,'Saurabh Patel',70000)
""")

con.commit()
print("Account Records Inserted Successfully!")

print("----Account Details----")
cur.execute("SELECT * FROM account")
for row in cur.fetchall():
    print(row)

# 1. Start Transanction 
try:
    cur.execute("BEGIN TRANSACTION")
    # 2. Insert records
    cur.execute("""
    INSERT INTO account VALUES
    (102349,'Amit Patil',90000)
    """)

    #3. Rollback changes
    cur.execute("ROLLBACK")
    print("Rollback completed!")

except pyodbc.Error as e:
    print("Error occured! :",e)
    con.rollback()

# 4. Demostrate transfer of money using transanction.
try:
    cur.execute("BEGIN TRANSACTION")
    # transfer 1000 from account 102348 to 102349
    cur.execute("""
    UPDATE account SET balance=balance-1000 WHERE acc_no=102348
    """)
    cur.execute("""
    UPDATE account SET balance=balance+1000 WHERE acc_no=102349
    """)

    #commit valid transanction.
    con.commit()
    print("Money transfered successfully!")
    print("Transaction completed!")

except pyodbc.Error as e:
    con.rollback()
    print("Error occured! :",e)

# display final records
print("----Final Account Details----")    
cur.execute("SELECT * FROM account")
for row in cur.fetchall():
    print(row)

con.close()