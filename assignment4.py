# assignment4.py

# Task 1: Check if a is greater than b
a = 20
b = 10
if a > b:
    print("a is greater than b")

# Task 2: Check if names are equal
name1 = "Haroon"
name2 = "Haroon"
if name1 == name2:
    print("Both names matched")

# Task 3: Check if first number is less than second
num1 = 5
num2 = 10
if num1 < num2:
    print("First number is less than second number")

# Task 4: Voting eligibility
age = 22
if age >= 18:
    print("You can vote")

# Task 5: Pass/Fail based on marks
marks = 75
if marks >= 50:
    print("Pass")
else:
    print("Fail")

# Task 6: Find which number is greater
n1 = 30
n2 = 45
if n1 > n2:
    print(f"{n1} is greater than {n2}")
else:
    print(f"{n2} is greater than {n1}")

# Task 7: Check empty string
empty_var = ""
if not empty_var:
    print("The variable is empty")

# Task 8: Check if name is available
my_name = "Haroon"
if my_name:
    print("Name is available")

# Task 9: Check truthy/falsy for 0
val = 0
if val:
    print("0 is truthy")
else:
    print("0 is falsy")

# Task 10: Check truthy/falsy for non-zero
val_non_zero = 5
if val_non_zero:
    print(f"{val_non_zero} is truthy")
else:
    print(f"{val_non_zero} is falsy")

# Task 11: Grade checker
student_marks = 85
if student_marks >= 80:
    print("A Grade")
else:
    print("Needs Improvement")

# Task 12: Login checker
username = "admin"
password = "123"
if username == "admin" and password == "123":
    print("Login Successful")
else:
    print("Invalid Username or Password")

