#   Error Handling

# Q.1 write program to handle division by zero error.
a= int(input("Enter a number: "))
b= int(input("Enter another number: "))
try:
    result = a / b
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
finally:
    print("Execution completed.")    


# Q.2 write program to handle invalid integer input.
a= input("Enter an integer: ")
try:
    a = int(a)
    print("You entered:", a)
except ValueError:
    print("Error: Invalid integer input.")
finally:
    print("Execution completed.")     


# Q.3 write program to handle to open a file and handle the "file not found" error.
f=input("Enter the file name to open: ")
try:
    with open(f, "r") as file:
        data = file.read()
        print("File contents:")
        print(data)
except FileNotFoundError:
    print("Error: File not found.")
finally:
    print("Execution completed.")


# Q.4 write program to demonstrate multiple exception blocks.
a= input("Enter a number: ")
try:
    a = int(a)
    print("You entered:", a)
except ValueError:
    print("Error: Invalid integer input.")
except Exception as e:
    print("An unexpected error occurred:", e)
finally:
    print("Execution completed.")    


# Q.5 write a program to use finally for resource cleanup.
str=input("Enter some text: ")
try:
    file = open("output.txt", "w")
    file.write(str)
    print("Text written to file.")
except Exception as e:
    print("An error occurred:", e)
finally:
    file.close()
    print("File closed. Execution completed.")


# Q.6 write a program to create a custom exception for invalid age (<18).
class InvalidAgeError(Exception):
    """Custom exception for invalid age."""
    pass
    
def check_age(age):
    if age < 18:
        raise InvalidAgeError("Invalid age: Age must be 18 or older.")
    else:
        print("Valid age:", age)
        
try:
    age = int(input("Enter your age: "))
    check_age(age)
except InvalidAgeError as e:
    print("Error:", e)
except ValueError:
    print("Error: Invalid integer input.")
finally:
    print("Execution completed.")


# Q.7 write a program to handle IndexError when accessing  a list.
list_input = input("Enter a list of numbers separated by spaces: ")
try:    
    numbers = list(map(int, list_input.split()))
    index = int(input("Enter the index of the element you want to access: "))
    print("Element at index {}: {}".format(index, numbers[index]))
except IndexError:
    print("Error: Index out of range.")
except ValueError:
    print("Error: Invalid integer input.")
finally:
    print("Execution completed.")    


# Q.8 write a program  thats takes two numbers and handles all possible errors.
a = input("Enter the first number: ")
b = input("Enter the second number: ")
try:
    a = int(a)
    b = int(b)
    result = a / b
    print("Result of division:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid integer input.")
except Exception as e:
    print("An unexpected error occurred:", e)
finally:
    print("Execution completed.")


# Q.9 write a  program to log errors to a file instead of printing them.
import logging

logging.basicConfig(filename="error.log", level=logging.ERROR)
try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    result = a / b
    print("Result of division:", result)    
except ZeroDivisionError:
    logging.error("Division by zero error occurred.")
except ValueError:
    logging.error("Invalid integer input error occurred.")  
except Exception as e:
    logging.error("An unexpected error occurred: %s", e)    
finally:
    print("Execution completed. Check error.log for details if any errors occurred.")


# Q.10 write a program that validates an email format and raises an exception for invalid ones.
email = input("Enter your email address: ")
class InvalidEmailError(Exception):
    """Custom exception for invalid email format."""
    pass
try:
    if "@" not in email or "." not in email.split("@")[-1]:
        raise InvalidEmailError("Invalid email format.")
    else:
        print("Valid email address:", email)
except InvalidEmailError as e:
    print("Error:", e)
    