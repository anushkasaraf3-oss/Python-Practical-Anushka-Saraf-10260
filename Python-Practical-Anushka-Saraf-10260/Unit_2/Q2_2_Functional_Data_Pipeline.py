# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0  # Global scope variable.

def fibonacci(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operation_count
    operation_count += 1
    if n < 2:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operation_count
    operation_count += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    global operation_count
    operation_count += 1
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):  # Default argument.
    return f"Hello, {name}!"

def show_profile(name, course):  # Keyword arguments can be used while calling.
    return f"{name} is studying {course}."

def local_scope_demo():
    message = "This variable is local to the function."
    return message

def main():
    global operation_count
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Fibonacci")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search (sorted list)")
        print("5. Lambda, filter and map pipeline")
        print("6. Arguments and scope demonstration")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("Enter n (0-20): "))
                if not 0 <= n <= 20:
                    print("Enter a value from 0 to 20.")
                    continue
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("Enter a non-negative number (0-20): "))
                if not 0 <= n <= 20:
                    print("Enter a value from 0 to 20.")
                    continue
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Enter value to search: "))
                index = recursive_binary_search(values, target)
                print("Sorted list:", values)
                print("Index:", index if index != -1 else "Not found")
            elif choice == "5":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                squared = list(map(lambda x: x ** 2, evens))
                discounted = list(map(lambda x: round(x * 0.90, 2), clean))
                print("Non-negative values:", clean)
                print("Even values:", evens)
                print("Squared even values:", squared)
                print("10% discounted values:", discounted)
            elif choice == "6":
                name = input("Enter name (blank for default): ").strip()
                print(greet(name) if name else greet())
                print(show_profile(name="Anushka", course="Python"))
                print(local_scope_demo())
                print("Global operation counter:", operation_count)
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input. Please enter numbers in the required format.")

    print("Total recursive operations executed:", operation_count)

if __name__ == "__main__":
    main()
