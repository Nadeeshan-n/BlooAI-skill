def factorial(number: int) -> int:
    if number < 0:
        raise ValueError("factorial requires a nonnegative integer")
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result
