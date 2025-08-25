# Python program to find factorial of a number using a loop

# Taking input
num = int(input("Enter a number: "))

factorial = 1

# Loop to calculate factorial
for i in range(1, num + 1):
    factorial *= i

print(f"The factorial of {num} is {factorial}")
