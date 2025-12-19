def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    return

def check_divisibility(num, divisor):
if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        raise ValueError("Both num and divisor must be numeric")
    if divisor == 0:
        raise ValueError("Divisor cannot be zero")
    
    return num % divisor == 0

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

result1 = check_divisibility(10, 2)
print(result1)  # Expected: True

result2 = check_divisibility(7, 3)
print(result2)  # Expected: False