# Function Definitions for the operations
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y
2
def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def modulus(x, y):
    return x % y

# Main Program for User Input and Logic
def calculator():
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")

    # Get user choice
    choice = input("Enter choice (1/2/3/4/5): ")

    # Error handling for invalid choice
    if choice not in ['1', '2', '3', '4', '5']:
        print("Invalid choice! Please select a valid operation.")
        return
    
    try:
        # Get two numbers from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numeric values.")
        return
    
    # Perform the operation based on the user's choice
    if choice == '1':
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"{num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    elif choice == '5':
        print(f"{num1} % {num2} = {modulus(num1, num2)}")

# Running the calculator
calculator()




