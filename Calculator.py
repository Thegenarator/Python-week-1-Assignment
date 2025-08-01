# Basic Calculator Program

# Get user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform calculation
while True:
    operation = input("Enter an operation (+, -, *, /): ")
    if operation == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
        break
    elif operation == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
        break
    elif operation == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
        break
    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Division by zero is not allowed.")
        break
    else:
        print("Invalid operation. Please enter +, -, * or /.")



