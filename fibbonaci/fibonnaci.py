def fibonacci_generator(n=None, max_value=None):
    """
    Generate Fibonacci sequence based on either term count or max value.
    
    Args:
        n (int, optional): Number of terms to generate
        max_value (int, optional): Maximum value threshold
    
    Returns:
        list: Fibonacci sequence meeting criteria
    
    Raises:
        ValueError: If neither n nor max_value is provided
    """
    if n is None and max_value is None:
        raise ValueError("Provide either 'n' (term count) or 'max_value'")
    
    sequence = []
    a, b = 0, 1
    
    if n is not None:
        for _ in range(n):
            sequence.append(a)
            a, b = b, a + b
    else:  # max_value mode
        while a <= max_value:
            sequence.append(a)
            a, b = b, a + b
    
    return sequence


# Example usage
if __name__ == "__main__":
    print("First 10 Fibonacci numbers:", fibonacci_generator(n=10))
    print("Fibonacci numbers ≤ 100:", fibonacci_generator(max_value=100))