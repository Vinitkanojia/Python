#   Functions

# Q.1 Function to check if number is prime .
def prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number: "))
if prime(n):
    print(n, "is a prime number")
else:
    print(n, "is not a prime number")


# Q.2 Function to reverse a string.
def reverse_string(s):
    return s[::-1]

s = input("Enter a string: ")
print("Reversed string is:", reverse_string(s))


# Q.3 Function to find factorial.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

n = int(input("Enter a number: "))
print("Factorial of", n, "is", factorial(n))


# Q.4 Function to calculate the simple interest.
def simple_interest(p, r, t):
    si = (p * r * t) / 100
    return si

p = float(input("Enter the principal amount: "))
r = float(input("Enter the rate of interest: "))
t = float(input("Enter the time period: "))
print("Simple interest is:", simple_interest(p, r, t))


# Q.5 Function to check if a word is palindrome.
def palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False
s = input("Enter a word: ")
if palindrome(s):
    print(s, "is a palindrome") 
else:
    print(s, "is not a palindrome")


# Q.6 Function to count vowels in a string.
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
s = input("Enter a string: ")
print("Total no. of vowels in String :", count_vowels(s))


# Q.7 Function to merge two lists.
def merge_lists(a, b):
    c=a+b
    return c

a=[1, 2, 3]
b=[4, 5, 6]
print("Merged list is:", merge_lists(a, b))


# Q.8 Functionto find GCD of two no. .
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("GCD of", a, "and", b, "is", gcd(a, b))


# Q.9 Function to find area of rectangle.
def area_rectangle(l, w):
    area = l * w
    return area

l = float(input("Enter length of rectangle: "))
w = float(input("Enter width of rectangle: "))
print("Area of rectangle is:", area_rectangle(l, w))


# Q.10 Function to check Armstrong number.
def  armstrong(n):
    temp = n
    sum = 0
    while temp > 0:
        digit = temp % 10
        sum += digit ** 3
        temp //= 10
    if sum == n:
        return True
    else:
        return False

n = int(input("Enter a number: "))
if armstrong(n):
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")