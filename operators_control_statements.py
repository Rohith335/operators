# Write a Python function that takes two integers as input and uses comparison operators to determine which number is larger, then prints out the result.

a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
if a > b:
    print(f"{a} is larger than {b}")
elif b > a:
    print(f"{b} is larger than {a}")
else:
    print("Both numbers are equal")

# Create a Python program that uses logical operators to evaluate the following conditions:
# Check if a given number is within a specified range (e.g., between 10 and 20).
# Determine if a string is not empty and its length is greater than 5 characters.
c=int(input("enter a number: "))
if c in range(10,21):
    print(f"{c} is in range of 10 and 20")
else:
    print(f"{c} is not in range of 10 and 20")
d=input("enter a string: ")
if d and len(d) > 5:
    print(f"The string '{d}' is not empty and its length is greater than 5 characters.")    


# Implement a simple calculator using conditional statements that takes in a basic arithmetic operation (e.g., addition, subtraction, multiplication, division) and two numbers, then performs the specified operation and prints the result.
A=int(input("Enter first number: "))
B=int(input("Enter second number: "))   
C=input("Enter an operation (+, -, *, /): ")
if C == "+":    
    print(f"The result of {A} + {B} is: {A + B}")
elif C == "-":
    print(f"The result of {A} - {B} is: {A - B}")
elif C == "*":
    print(f"The result of {A} * {B} is: {A * B}")
elif C == "/":
    print(f"The result of {A} / {B} is: {A / B}")
# Develop a Python script that uses conditional statements to classify a given age into different categories (e.g., child, teenager, adult, senior) based on predefined age ranges.
age=int(input("Enter your age: "))
if age < 13:
    print("you are a child")
elif age < 19:
    print("you are a teenager")
elif age < 65:
    print("you are an adult")
else:
    print("you are a senior")
# Use conditional statements to write a Python program that simulates a simple login system, where users can enter a username and password, and the system checks if the credentials are valid (compare against hardcoded values).
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "password123":
    print("Login successful!")
else:
    print("Invalid username or password.")