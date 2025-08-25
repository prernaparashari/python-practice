# Find maximum and minimum in a list without built-in functions

def find_max_min(lst):
    maximum = lst[0]
    minimum = lst[0]
    
    for num in lst:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return maximum, minimum

# Example
numbers = [23, 11, 45, 67, 2, 89, 34]
max_val, min_val = find_max_min(numbers)

print("List:", numbers)
print("Maximum:", max_val)
print("Minimum:", min_val)
