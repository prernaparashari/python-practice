# Python program to swap two numbers without using a third variable

# Taking input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Before swapping: a = {a}, b = {b}")

# Swapping without third variable
a, b = b, a

print(f"After swapping: a = {a}, b = {b}")
