def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

def calculator():
    print("Simple Command-Line Calculator")
    print("Operations: +, -, *, /")
    
    while True:
        try:
            num1 = float(input("\nEnter first number (or 'q' to quit): "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))
            
            if operator == "+":
                result = add(num1, num2)
            elif operator == "-":
                result = subtract(num1, num2)
            elif operator == "*":
                result = multiply(num1, num2)
            elif operator == "/":
                result = divide(num1, num2)
            else:
                print("Error: Invalid operator.")
                continue
            
            print(f"Result: {result}")
        
        except ValueError:
            user_input = input("Invalid input. Do you want to quit? (y/n): ")
            if user_input.lower() == "y":
                break
            else:
                continue

calculator()
