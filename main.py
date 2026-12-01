"""Entry point for the Git Lab project."""

from greeting import get_greeting
from calculator import add, subtract, multiply, divide, power
from utils import print_line


def main():
    print(get_greeting("Student"))
    print_line()

    a, b = 10, 5
    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    print(f"{a} / {b} = {divide(a, b)}")
    print(f"{a} ^ {b} = {power(a, b)}")

    print_line()
    print("Program finished.")


if __name__ == "__main__":
    main()