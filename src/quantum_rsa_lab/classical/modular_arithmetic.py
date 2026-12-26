def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor of a and b using the Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return abs(a)