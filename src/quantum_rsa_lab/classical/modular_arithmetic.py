def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor of a and b using the Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return abs(a)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) such that a*x + b*y = g = gcd(a, b)"""
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)  # first line call yourself recursively
    return g, y1, x1 - (a // b) * y1  # second line return the values of g, x, y


def modinv(a: int, m: int) -> int:
    """Return x such that (a * x) % n == 1."""
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError(
            f"No modular inverse for {a} mod {m}, since they are not coprime."
        )
    return x % m
