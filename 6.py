# Python program to print Fibonacci series up to n terms

# Taking input
n = int(input("Enter the number of terms: "))

# First two terms
a, b = 0, 1

fibonacci_series = []

for i in range(n):
    fibonacci_series.append(a)
    a, b = b, a + b

# Printing the series
print("Fibonacci Series:", fibonacci_series)
