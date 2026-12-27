import pytest

from quantum_rsa_lab.classical.modular_arithmetic import extended_gcd, gcd


@pytest.mark.parametrize("a, b, expected", [(48, 18, 6), (100, 25, 25), (17, 13, 1)])
def test_gcd(a: int, b: int, expected: int) -> None:
    assert gcd(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected_g",
    [
        (240, 46, 2),
        (40, 7, 1),
        (7, 0, 7),
    ],
)
def test_extended_gcd(a: int, b: int, expected_g: int) -> None:
    g, _, _ = extended_gcd(a, b)
    assert g == expected_g


@pytest.mark.parametrize("a, b", [(240, 46), (40, 7), (7, 0), (17, 13)])
def test_extended_gcd_bezout_identity(a: int, b: int) -> None:
    g, x, y = extended_gcd(a, b)
    assert a * x + b * y == g
