# Check if a string is a palindrome

def is_palindrome(s):
    s = s.lower().replace(" ", "")  # ignore case and spaces
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# Example
text = input("Enter a string: ")
if is_palindrome(text):
    print("Yes! It is a palindrome.")
else:
    print("No, it is not a palindrome.")
