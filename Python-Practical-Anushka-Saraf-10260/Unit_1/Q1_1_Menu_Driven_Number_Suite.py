# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 1
# Question Number: 1.1
# Menu-Driven Number Theory & Pattern Suite

import math

def get_integer(prompt):
    """Read and validate an integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")

def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    return n >= 0 and sum(int(digit) ** power for digit in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def show_pyramid(rows):
    for i in range(1, rows + 1):
        for number in range(1, i + 1):
            print(number, end=" ")
        print()

def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN MENU =====")
        print("1. Prime factors and prime check")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Future option (placeholder)")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if not choice.isdigit():
            print("Invalid choice. Try again.")
            continue

        choice = int(choice)
        if choice == 0:
            print("Program closed.")
            break
        elif choice == 1:
            n = get_integer("Enter a positive integer: ")
            if n <= 0:
                print("Number must be positive.")
                continue
            print("Prime factors:", prime_factors(n))
            print("Prime number:", "Yes" if is_prime(n) else "No")
        elif choice == 2:
            n = get_integer("Enter a non-negative integer: ")
            if n < 0:
                print("Number must be non-negative.")
                continue
            print("Armstrong number:", "Yes" if is_armstrong(n) else "No")
            print("Palindrome:", "Yes" if is_palindrome(n) else "No")
        elif choice == 3:
            a = get_integer("Enter first integer: ")
            b = get_integer("Enter second integer: ")
            gcd_value = math.gcd(a, b)
            lcm_value = abs(a * b) // gcd_value if gcd_value else 0
            print("GCD:", gcd_value)
            print("LCM:", lcm_value)
        elif choice == 4:
            rows = get_integer("Enter number of rows (1-20): ")
            if not 1 <= rows <= 20:
                print("Rows must be between 1 and 20.")
                continue
            show_pyramid(rows)
        elif choice == 5:
            pass  # Reserved for a future menu option.
            print("This option will be added in a future version.")
        else:
            print("Choice must be from 0 to 5.")

if __name__ == "__main__":
    main()
