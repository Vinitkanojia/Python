#    Loops

# Print no. from 1 to 10.

'''for i in range(1,11):
    print(i)'''
a=1
while a<=10:
    print(a)
    a+=1

# Q.2 Display multiplication table for given number.
num=int(input("Enter a number: "))
i=1
while i<=10:
    print(num, "x", i, "=", num*i)
    i+=1

# Q.3 Find factorial of a number.
num=int(input("Enter a number: "))
fact=1
while num>0:
    fact=fact*num
    num-=1
print("Factorial is:", fact)

# Q.4 Generate the first N Fibonacci numbers.
num = int(input("Enter the number for Fibonacci numbers: "))
a, b = 0, 1

for _ in range(num):
    print(a, end=" ")
    a, b = b, a + b

# Q.5 Check if a number is prime.
num = int(input("Enter a number: "))
# to check the no. is prime.
if num > 1:
    for i in range(2, num):
        if (num % i) == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")

# Q.6 Reverse a number (eg. 123 to 321).A
num = int(input("Enter a number: "))
rev = 0
# Reverse the number formula: rev = rev * 10 + dig 
while num > 0:
    dig = num % 10
    rev = rev * 10 + dig
    num //= 10
print("The reversed number is:", rev)

# Q.7 Count digit in  a number.
num = int(input("Enter a number: "))
count = 0
# Count the number of digits in the number
while num > 0:
    # Count the number of digits
    num //= 10
    count += 1
print("The number of digits is:", count)

# Q.8 Find sum of even numbers between 1 to 100.
sum = 0
for i in range(1, 101):
    if i % 2 == 0:
        sum += i
print("The sum of even numbers between 1 to 100 is:", sum)

# Q.9 Print a Pyramid pattern.
num = int(input("Enter the number to print pyramid: "))
# Loop through each row of the pyramid
for i in range(num):
    # Print spaces and asterisks for the current row
    print(" " * (num - i - 1) + "*" * (2 * i + 1))

# Q.10 Find all Divisors of a number.
num = int(input("Enter a number: "))
# Loop through all numbers from 1 to the given number
for i in range(1, num + 1):
    # Check if the current number is a divisor of the given number
    if num % i == 0:
        print(i, end=" ")
        