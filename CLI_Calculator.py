def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

def calculator():
    print("Command Line Interface Calculator")
    print("Operations: + , - , * , /")
    print("Type 'exit' to quit.\n")

    while True:
        choice = input("Enter operation (+, -, *, /) or 'exit': ")

        if choice.lower() == "exit":
            print("Exiting Calculator.")
            break

        if choice not in ["+", "-", "*", "/"]:
            print("Invalid operation. Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number. Try again.")
            continue

        if choice == "+":
            print("Result:", add(num1, num2))
        elif choice == "-":
            print("Result:", subtract(num1, num2))
        elif choice == "*":
            print("Result:", multiply(num1, num2))
        elif choice == "/":
            print("Result:", divide(num1, num2))

        print()


if __name__ == "__main__":
    calculator()
