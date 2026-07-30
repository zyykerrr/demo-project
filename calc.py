"""A simple CLI calculator."""
import sys


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b


def power(a, b):
    return a ** b


def main():
    if len(sys.argv) != 4:
        print("Usage: python calc.py <operation> <a> <b>")
        print("Operations: add, sub, mul, div, pow")
        sys.exit(1)

    op = sys.argv[1]
    a = float(sys.argv[2])
    b = float(sys.argv[3])

    operations = {
        "add": lambda: f"{a} + {b} = {add(a, b)}",
        "sub": lambda: f"{a} - {b} = {subtract(a, b)}",
        "mul": lambda: f"{a} * {b} = {multiply(a, b)}",
        "div": lambda: f"{a} / {b} = {divide(a, b)}",
        "pow": lambda: f"{a} ^ {b} = {power(a, b)}",
    }

    if op not in operations:
        print(f"Unknown operation: {op}")
        print("Available: add, sub, mul, div, pow")
        sys.exit(1)

    print(operations[op]())


if __name__ == "__main__":
    main()