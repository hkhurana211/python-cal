# 🧮 Interactive Command-Line Calculator

A professional, feature-rich command-line calculator written entirely in Python. This project is designed as a template for B.Tech students (3rd-year level), showcasing robust programming patterns, structured coding conventions (PEP 8), exception handling, and terminal interface design.

---

## 📂 Project Folder Structure

```
cal/
├── calculator.py   # Main application source code containing mathematical functions, history, and CLI loop
└── README.md       # Professional documentation and usage guide
```

---

## ✨ Features

### Core Features (Requirements)
*   **Modular Math Functions**: Separate, dedicated functions for each arithmetic operation.
*   **Standard Operations**:
    *   Addition (`+`)
    *   Subtraction (`-`)
    *   Multiplication (`*`)
    *   Division (`/`) with strict division-by-zero protection.
*   **Sturdy Application Loop**: Runs continuously using an interactive `while` loop until the user chooses to exit.
*   **Stateful History Storage**: Automatically logs all calculations during the session.
*   **End-of-Session Summary**: Displays the complete calculation history before exiting.
*   **Input Validation & Exception Handling**: Uses `try-except` blocks to handle non-numeric inputs gracefully, preventing program crashes.

### Bonus Features Included
*   **Percentage Calculation** (`is what % of`)
*   **Power / Exponentiation** ($x^y$)
*   **Square Root** ($\sqrt{x}$) with verification that inputs are non-negative.
*   **Modulus / Remainder** (`%`)
*   **View History Menu Item**: Inspect calculations at any time during execution.
*   **Clear History Menu Item**: Flush the calculator's memory.
*   **Exit Program Menu Item**: Safely quit the app with history output.

---

## 🛠️ Requirements

*   **Python Version**: Python 3.6 or higher.
*   **External Dependencies**: None. Uses only Python standard library components (`math` and `typing`).

---

## 🚀 Installation & Running

### 1. Prerequisite
Ensure you have Python installed on your system. You can check by running:
```bash
python --version
```

### 2. Run the Program
Navigate to the directory containing `calculator.py` and run the script:
```bash
python calculator.py
```

---

## 📖 Code Structure & Explanation

The application code in `calculator.py` is divided into three logical layers:

### 1. Mathematical Logic Layer
Each math operation is decoupled from the UI. They accept parameters, execute operations, and return floating-point values. They also raise exceptions when logical rules are violated:
*   `add(x, y)`: Returns the sum $x + y$.
*   `subtract(x, y)`: Returns the difference $x - y$.
*   `multiply(x, y)`: Returns the product $x \times y$.
*   `divide(x, y)`: Returns $x / y$. If $y == 0$, it raises a `ValueError` which prevents crashes and displays an error message.
*   `square_root(x)`: Checks if $x \ge 0$, then calls Python's `math.sqrt(x)`. If $x < 0$, raises a `ValueError`.
*   `power(x, y)`: Calculates $x^y$ using `math.pow()`. Catches overflow or imaginary number calculations.

### 2. Input & Formatting Utilities
*   `get_numeric_input(prompt)`: Prompts for input and casts it to a float. If the user enters a non-numeric string, it catches the `ValueError`, prints an error message, and prompts again.
*   `format_number(val)`: Renders floats neatly. If a number is a whole integer (like `15.0`), it removes the trailing `.0` (displaying `15`). For other floats, it formats to up to 6 decimal places and removes trailing zeros.

### 3. Controller & Main Loop Layer
*   `main()`: Runs the application loop.
    *   Stores results in a list called `history`.
    *   Displays the interactive options menu.
    *   Takes menu options and uses an `if-elif-else` control flow structure to route selections.
    *   Validates choices and initiates the appropriate function calls.
    *   Prints history summaries on exit.

---

## ⚠️ Limitations

*   **Real Number Domain Only**: The square root operation does not support complex numbers (e.g., trying to calculate $\sqrt{-9}$ results in an error message rather than returning `3i`).
*   **Command Line Interface Only**: This application runs in a terminal environment and does not feature a graphical user interface (GUI).
*   **Volatile Session History**: The calculation history is stored in memory (`list` data structure) and is cleared once the command line session is closed.
*   **Floating-Point Precision**: Standard floating-point representation limits apply (e.g., $0.1 + 0.2$ may display slight representation drift, though numbers are cleanly formatted).

---

## 📝 Example Output

### Menu Interface
```text
╔═══════════════════════════════════════════╗
║      *** PYTHON COMMAND-LINE CALCULATOR ***   ║
╠═══════════════════════════════════════════╣
║  1. Addition (+)                         ║
║  2. Subtraction (-)                      ║
║  3. Multiplication (*)                   ║
║  4. Division (/)                         ║
║  5. Modulus (%)                          ║
║  6. Power (x^y)                          ║
║  7. Square Root (√x)                     ║
║  8. Percentage (%)                       ║
║  9. View History                         ║
║  10. Clear History                       ║
║  11. Exit Program                        ║
╚═══════════════════════════════════════════╝
Select an option (1-11): 1
```

### Operation Execution
```text
--- Performing Operation: Option 1 ---
Enter first number: 12.5
Enter second number: 7.5

Result: 12.5 + 7.5 = 20

Press Enter to return to the menu...
```

### Handling Division by Zero
```text
Select an option (1-11): 4

--- Performing Operation: Option 4 ---
Enter first number: 50
Enter second number: 0

Error: Division by zero is mathematically undefined. Cannot divide by zero.

Press Enter to return to the menu...
```

### Handling Invalid Inputs (Exception Handling)
```text
Select an option (1-11): 1

--- Performing Operation: Option 1 ---
Enter first number: abc
[ERROR] Invalid numeric input! Please enter numbers only (e.g., 10, -5.5, 3.14).
Enter first number: 10
Enter second number: def
[ERROR] Invalid numeric input! Please enter numbers only (e.g., 10, -5.5, 3.14).
Enter second number: 5

Result: 10 + 5 = 15

Press Enter to return to the menu...
```

### View Calculation History
```text
Select an option (1-11): 9

=============================================
           CALCULATION HISTORY             
=============================================
  [1] 12.5 + 7.5 = 20
  [2] 10 + 5 = 15
=============================================

Press Enter to return to the menu...
```

### Exit and Terminal Screen
```text
Select an option (1-11): 11

Exiting program...

=============================================
           CALCULATION HISTORY             
=============================================
  [1] 12.5 + 7.5 = 20
  [2] 10 + 5 = 15
=============================================

Thank you for using Python Calculator. Goodbye!
```
