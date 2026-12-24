# Final Interships Evaluations


import pyodbc

con=pyodbc.connect(
    'Driver={ODBC Driver 18 for SQL Server};'
    'Server=LAPTOP-5326D5DB\\SQLEXPRESS;'
    'Database=messmanagement_db;'
    'Trusted_Connection=yes;'    
    'TrustServerCertificate=Yes;'
 )

cur=con.cursor()

# insert the records
#-- Mess
cur.execute("""
INSERT INTO Mess (MessName, Location)
VALUES
('Boys Mess', 'Surat'),
('Girls Mess', 'Surat')
""")

#-- Students
cur.execute("""
INSERT INTO Students
(StudentName, Gender, Phone, Email, MessID)
VALUES
('Aman', 'Male', '9876543210', 'aman@gmail.com', 1),
('Karan', 'Male', '9876543211', 'karan@gmail.com', 1),
('Priya', 'Female', '9876543212', 'priya@gmail.com', 2),
('Vinit', 'Male', '9876543213', 'vinit@gmail.com', 1),
('Neha', 'Female', '9876543214', 'neha@gmail.com', 2)
""")

#-- Meal Types
cur.execute("""
INSERT INTO MealTypes (MealName)
VALUES
('Breakfast'),
('Lunch'),
('Dinner')
""")

#-- Menu
cur.execute("""
INSERT INTO Menu
(MealDate, MealTypeID, FoodItems, Price)
VALUES
('2026-12-24', 1, 'Poha and Tea', 40),
('2026-12-24', 2, 'Dal Rice and Roti', 80),
('2026-12-24', 3, 'Paneer and Roti', 100),
('2026-12-25', 1, 'Idli and Sambar', 50),
('2026-12-25', 2, 'Veg Thali', 90),
('2026-12-25', 3, 'Pulao and Raita', 100)
""")

#-- Attendance
cur.execute("""
INSERT INTO Attendance
(StudentID, MenuID, AttendanceDate, Status)
VALUES
(1, 1, '2026-12-24', 'Present'),
(2, 1, '2026-12-24', 'Present'),
(3, 1, '2026-12-24', 'Absent'),
(4, 2, '2026-12-24', 'Present'),
(5, 2, '2026-12-24', 'Present'),
(1, 3, '2026-12-24', 'Present'),
(2, 3, '2026-12-24', 'Absent'),
(3, 3, '2026-12-24', 'Present')
""")

#-- Payments
cur.execute("""
INSERT INTO Payments
(StudentID, Amount, PaymentDate, PaymentStatus, PaymentMethod)
VALUES
(1, 3000, '2026-12-01', 'Paid', 'UPI'),
(2, 2500, '2026-12-02', 'Paid', 'Cash'),
(3, 3000, '2026-12-03', 'Pending', 'UPI'),
(4, 2000, '2026-12-04', 'Paid', 'Cash'),
(5, 3000, '2026-12-05', 'Pending', 'UPI')
""")

con.commit()
print("Records Inserted Successfully!")

# Write 15 bussiness queries

# 1. Display all students
print("----All Students-----")
cur.execute("SELECT * FROM students")
for row in cur.fetchall():
    print(row)

# 2. Display student names with mess names
print("----Student Names with Mess Names-----")
cur.execute("""
SELECT
    S.StudentID,
    S.StudentName,
    M.MessName
FROM Students S
INNER JOIN Mess M
ON S.MessID = M.MessID
""")
for row in cur.fetchall():
    print(row)

# 3. Display all male students
print("----Male Students-----")
cur.execute("""
SELECT *
FROM Students
WHERE Gender = 'Male'
""")
for row in cur.fetchall():
    print(row)

# 4. Display today's food menu
print("----Today's Food Menu-----")
cur.execute("""
SELECT
    Menu.MealDate,
    MealTypes.MealName,
    Menu.FoodItems,
    Menu.Price
FROM Menu
INNER JOIN MealTypes
ON Menu.MealTypeID = MealTypes.MealTypeID
WHERE Menu.MealDate = '2026-12-24'
""")
for row in cur.fetchall():
    print(row)

# 5.Display students who are present
print("----Students Present-----")
cur.execute("""
SELECT
    S.StudentName,
    A.AttendanceDate,
    A.Status
FROM Attendance A
INNER JOIN Students S
ON A.StudentID = S.StudentID
WHERE A.Status = 'Present'
""")
for row in cur.fetchall():
    print(row)

# 6.display absent students
print("----Students Absent-----")
cur.execute("""
SELECT
    S.StudentName,
    A.AttendanceDate
FROM Attendance A
INNER JOIN Students S
ON A.StudentID = S.StudentID
WHERE A.Status = 'Absent'
""")
for row in cur.fetchall():
    print(row)

# 7. Count total students in each mess
print("----Total Students in Each Mess-----")
cur.execute("""
SELECT
    M.MessName,
    COUNT(S.StudentID) AS TotalStudents
FROM Mess M
LEFT JOIN Students S
ON M.MessID = S.MessID
GROUP BY M.MessName
""")
for row in cur.fetchall():
    print(row)


# 8. Calculate total payment received
print("----Total Payment Received-----")
cur.execute("""
SELECT
    SUM(Amount) AS TotalPayment
FROM Payments
WHERE PaymentStatus = 'Paid'
""")
for row in cur.fetchall():
    print(row)

# 9.display students who have pending payments
print("----Students Who Have Pending Payments-----")
cur.execute("""
SELECT
    S.StudentName,
    P.Amount,
    P.PaymentStatus
FROM Students S
INNER JOIN Payments P
ON S.StudentID = P.StudentID
WHERE P.PaymentStatus = 'Pending'
""")
for row in cur.fetchall():
    print(row)


# 10. Display the highest meal price
print("----Highest Meal Price-----")
cur.execute("""
SELECT MAX(Price) AS HighestMealPrice
FROM Menu
""")
for row in cur.fetchall():
    print(row)

# 11. display average meal price
print("----Average Meal Price-----")
cur.execute("""
SELECT AVG(Price) AS AverageMealPrice
FROM Menu
""")
for row in cur.fetchall():
    print(row)

# 12. Count attendance of each student
print("----count attendance of each student-----")
cur.execute("""
SELECT
    S.StudentName,
    COUNT(A.AttendanceID) AS TotalMeals
FROM Students S
LEFT JOIN Attendance A
ON S.StudentID = A.StudentID
AND A.Status = 'Present'
GROUP BY S.StudentName
""")
for row in cur.fetchall():
    print(row)

# 13. Display students who paid more than ₹2500
print("----Students who paid more than ₹250----")
cur.execute("""
SELECT
    S.StudentName,
    P.Amount
FROM Students S
INNER JOIN Payments P
ON S.StudentID = P.StudentID
WHERE P.Amount > 2500
""")
for row in cur.fetchall():
    print(row)

# 14. Calculate total revenue by payment method
print("----Total revenue by payment method----")
cur.execute("""
SELECT
    PaymentMethod,
    SUM(Amount) AS TotalRevenue
FROM Payments
WHERE PaymentStatus = 'Paid'
GROUP BY PaymentMethod
""")
for row in cur.fetchall():
    print(row)

# 15. Display the most popular meal type
cur.execute("""
SELECT TOP 1
    MT.MealName,
    COUNT(A.AttendanceID) AS TotalAttendance
FROM Attendance A
INNER JOIN Menu M
ON A.MenuID = M.MenuID
INNER JOIN MealTypes MT
ON M.MealTypeID = MT.MealTypeID
WHERE A.Status = 'Present'
GROUP BY MT.MealName
ORDER BY TotalAttendance DESC
""")
for row in cur.fetchall():
    print(row)


# Optimize at Least 3 Queries

# 1. Students Table
print("----Students Table----")
cur.execute("""
SELECT *
FROM Students
WHERE Gender = 'Male'
""")
for row in cur.fetchall():
    print(row)

# 2. Payments Table  
print("----Payments Table---")
cur.execute("""
SELECT *
FROM Payments
WHERE PaymentStatus = 'Pending'
""")
for row in cur.fetchall():
    print(row)

#3.Attendance Table
print("----Attendance Table----")
cur.execute("""
SELECT StudentID, AttendanceDate, Status
FROM Attendance
WHERE Status = 'Present'
AND AttendanceDate = '2026-12-24'
""")
for row in cur.fetchall():
    print(row)

con.close()
