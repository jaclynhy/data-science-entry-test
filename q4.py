def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    return

 reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

result1 = string_reverse("Hello World")
print(result1)

result2 = string_reverse("Python")
print(result2)