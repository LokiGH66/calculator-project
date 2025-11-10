def add_numbers(a, b):
    """
    Calculate the sum of two numbers
    Args:
        a: first number
        b: second number
    Returns:
        sum of a and b
    """
    return a + b

if __name__ == "__main__":
    # Example usage
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")