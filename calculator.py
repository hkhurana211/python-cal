#!/usr/bin/env python3
"""
Professional Command-Line Calculator
-----------------------------------
A feature-rich, interactive command-line calculator written in Python.
This project is designed as a model project for a B.Tech 3rd-year student,
demonstrating Python best practices, structured functions, exception handling,
type hinting, and clean console user interface design.

Author: Senior Python Developer
"""

import math
from typing import List, Union


# =====================================================================
# 1. CORE MATHEMATICAL OPERATION FUNCTIONS
# =====================================================================

def add(x: float, y: float) -> float:
    """Returns the sum of two numbers."""
    return x + y


def subtract(x: float, y: float) -> float:
    """Returns the difference of two numbers (x minus y)."""
    return x - y


def multiply(x: float, y: float) -> float:
    """Returns the product of two numbers."""
    return x * y


def divide(x: float, y: float) -> float:
    """
    Returns the quotient of two numbers (x divided by y).
    Raises ValueError if division by zero is attempted.
    """
    if y == 0:
        raise ValueError("Division by zero is mathematically undefined.")
    return x / y


# =====================================================================
# BONUS MATHEMATICAL OPERATION FUNCTIONS
# =====================================================================

def modulus(x: float, y: float) -> float:
    """
    Returns the remainder of division of x by y (x modulo y).
    Raises ValueError if y is zero.
    """
    if y == 0:
        raise ValueError("Modulo by zero is mathematically undefined.")
    return x % y


def power(x: float, y: float) -> float:
    """
    Returns x raised to the power of y (x^y).
    Raises ValueError for mathematically complex results in real domain (e.g., negative base to fractional power).
    """
    try:
        return math.pow(x, y)
    except ValueError:
        raise ValueError("Math domain error: Real result does not exist (e.g., negative base with fractional exponent).")
    except OverflowError:
        raise ValueError("Overflow error: Result is too large to represent.")


def square_root(x: float) -> float:
    """
    Returns the square root of x.
    Raises ValueError if x is negative (real number domain restriction).
    """
    if x < 0:
        raise ValueError("Square root of a negative number is undefined in the real domain.")
    return math.sqrt(x)


def percentage(value: float, total: float) -> float:
    """
    Calculates what percentage value is of total.
    Raises ValueError if total is zero.
    """
    if total == 0:
        raise ValueError("Cannot calculate percentage of a total that is zero.")
    return (value / total) * 100


# =====================================================================
# 2. UTILITY & HELPER FUNCTIONS
# =====================================================================

def format_number(val: float) -> str:
    """
    Formats float numbers to look clean.
    If the value is a whole number (e.g. 5.0), it prints as an integer '5'.
    Otherwise, it strips unnecessary trailing zeroes and formats up to 6 decimal places.
    """
    # Check if the number is close enough to a whole number to represent as int
    if val.is_integer():
        return str(int(val))
    # Otherwise, round to 6 decimal places and strip trailing zeros/dot
    formatted = f"{val:.6f}".rstrip('0').rstrip('.')
    return formatted


def get_numeric_input(prompt: str) -> float:
    """
    Safely gets a numeric (float) input from the user.
    Continues to prompt the user until a valid number is entered.
    Uses exception handling to catch invalid inputs like letters or empty strings.
    """
    while True:
        try:
            user_input = input(prompt).strip()
            # If the user presses enter without typing anything
            if not user_input:
                print("[WARNING] Input cannot be empty. Please enter a valid number.")
                continue
            return float(user_input)
        except ValueError:
            print("[ERROR] Invalid numeric input! Please enter numbers only (e.g., 10, -5.5, 3.14).")


def display_history(history: List[str]) -> None:
    """
    Renders and prints the list of calculations recorded in history.
    """
    print("\n" + "=" * 45)
    print("           CALCULATION HISTORY             ")
    print("=" * 45)
    if not history:
        print("  No calculations recorded yet in this session.")
    else:
        for idx, entry in enumerate(history, 1):
            print(f"  [{idx}] {entry}")
    print("=" * 45 + "\n")


# =====================================================================
# 3. MAIN TERMINAL USER INTERFACE
# =====================================================================

def main() -> None:
    """
    Main controller function of the calculator.
    Manages the menu loop, user selections, operation calls, error handling,
    and history recording.
    """
    # Calculation history list container
    history: List[str] = []

    # Outer application execution loop
    while True:
        # Display Menu UI
        print("\n" + "╔" + "═" * 43 + "╗")
        print("║      *** PYTHON COMMAND-LINE CALCULATOR ***   ║")
        print("╠" + "═" * 43 + "╣")
        print("║  1. Addition (+)                         ║")
        print("║  2. Subtraction (-)                      ║")
        print("║  3. Multiplication (*)                   ║")
        print("║  4. Division (/)                         ║")
        print("║  5. Modulus (%)                          ║")
        print("║  6. Power (x^y)                          ║")
        print("║  7. Square Root (√x)                     ║")
        print("║  8. Percentage (%)                       ║")
        print("║  9. View History                         ║")
        print("║  10. Clear History                       ║")
        print("║  11. Exit Program                        ║")
        print("╚" + "═" * 43 + "╝")

        # Get menu selection
        choice = input("Select an option (1-11): ").strip()

        # Handle menu decisions using an if-elif-else construct
        if choice == '11':
            # Exit option
            print("\nExiting program...")
            # Requirement 7: display the complete calculation history before exiting.
            display_history(history)
            print("Thank you for using Python Calculator. Goodbye!\n")
            break

        elif choice == '9':
            # View history option
            display_history(history)

        elif choice == '10':
            # Clear history option
            history.clear()
            print("\nCalculation history has been cleared successfully!")

        elif choice in ('1', '2', '3', '4', '5', '6', '8'):
            # Two-operand operations
            print(f"\n--- Performing Operation: Option {choice} ---")
            
            # Request numeric inputs with exception safety (Requirement 10)
            num1 = get_numeric_input("Enter first number: ")
            num2 = get_numeric_input("Enter second number: ")

            # Task 3: Use if-elif-else statements to handle different operations and potential errors
            if choice == '1':
                result = add(num1, num2)
                op_symbol = "+"
                has_error = False
            elif choice == '2':
                result = subtract(num1, num2)
                op_symbol = "-"
                has_error = False
            elif choice == '3':
                result = multiply(num1, num2)
                op_symbol = "*"
                has_error = False
            elif choice == '4':
                # Handle potential error (division by zero) using conditional logic (Task 3 / Req 5)
                if num2 == 0:
                    print("\nError: Division by zero is mathematically undefined. Cannot divide by zero.")
                    has_error = True
                else:
                    result = divide(num1, num2)
                    op_symbol = "/"
                    has_error = False
            elif choice == '5':
                # Handle potential error (modulo by zero) using conditional logic (Task 3)
                if num2 == 0:
                    print("\nError: Modulo by zero is mathematically undefined. Cannot divide by zero.")
                    has_error = True
                else:
                    result = modulus(num1, num2)
                    op_symbol = "%"
                    has_error = False
            elif choice == '6':
                try:
                    result = power(num1, num2)
                    op_symbol = "^"
                    has_error = False
                except ValueError as e:
                    print(f"\nError: {e}")
                    has_error = True
            elif choice == '8':
                # Handle potential error (percentage of a total that is zero) using conditional logic (Task 3)
                if num2 == 0:
                    print("\nError: Cannot calculate percentage of a total that is zero.")
                    has_error = True
                else:
                    result = percentage(num1, num2)
                    op_symbol = "is what % of"
                    has_error = False

            if not has_error:
                # Format inputs/outputs for readability
                n1_str = format_number(num1)
                n2_str = format_number(num2)
                res_str = format_number(result)

                # Format full string and store in history (Task 5: history list)
                if choice == '8':
                    history_entry = f"{n1_str} {op_symbol} {n2_str} = {res_str}%"
                else:
                    history_entry = f"{n1_str} {op_symbol} {n2_str} = {res_str}"
                
                history.append(history_entry)

                # Output result to user
                print(f"\nResult: {history_entry}")

        elif choice == '7':
            # One-operand operations (Square Root)
            print("\n--- Performing Operation: Square Root (√x) ---")
            num = get_numeric_input("Enter the number: ")

            # Handle potential error (square root of negative number) using conditional logic (Task 3)
            if num < 0:
                print("\nError: Square root of a negative number is undefined in the real domain.")
            else:
                result = square_root(num)
                
                # Format output for clean representation
                num_str = format_number(num)
                res_str = format_number(result)
                
                history_entry = f"√({num_str}) = {res_str}"
                history.append(history_entry)

                print(f"\nResult: {history_entry}")

        else:
            # Handle invalid choices (Requirement 10: menu fallback warning)
            print("\nInvalid choice! Please select a valid number from 1 to 11.")

        # Brief pause between operations to make terminal flow natural
        input("\nPress Enter to return to the menu...")


# Ensures the script runs only when executed directly and not when imported
if __name__ == '__main__':
    main()