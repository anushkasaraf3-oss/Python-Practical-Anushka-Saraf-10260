# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(operation, a, b=None):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0:
            raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin":
        return math.sin(math.radians(a))
    if operation == "cos":
        return math.cos(math.radians(a))
    if operation == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

def main():
    operations = ["add", "subtract", "multiply", "divide", "power",
                  "sqrt", "log", "sin", "cos", "tan"]
    print("Operations:", ", ".join(operations))
    print("Enter 'exit' as operation to stop.")

    while True:
        operation = input("\nOperation: ").strip().lower()
        if operation == "exit":
            break
        try:
            if operation not in operations:
                raise ValueError("Unsupported operation.")
            a = float(input("Enter first number: "))
            b = None
            if operation in {"add", "subtract", "multiply", "divide", "power"}:
                b = float(input("Enter second number: "))
            result = calculate(operation, a, b)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except NegativeSqrtError as error:
            print("Custom error:", error)
        except ValueError as error:
            print("Input error:", error)
        except OverflowError:
            print("Error: Result is too large.")
        else:
            record = f"{operation}({a}{', ' + str(b) if b is not None else ''}) = {result}"
            history.append(record)
            print("Result:", result)
        finally:
            print("Audit status: calculation attempt completed.")

    print("\n===== VALID CALCULATION HISTORY =====")
    for item in history:
        print(item)
    print("Valid calculations:", len(history))

if __name__ == "__main__":
    main()
