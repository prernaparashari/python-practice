# Reverse a string without slicing

def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str   # put each char in front
    return reversed_str

# Example
text = input("Enter a string: ")
print("Reversed string:", reverse_string(text))
