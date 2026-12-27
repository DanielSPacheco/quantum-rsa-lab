import pytest

from quantum_rsa_lab.classical.modular_arithmetic import extended_gcd, gcd, modinv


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


@pytest.mark.parametrize("a, n, expected", [(3, 7, 5), (7, 40, 23), (17, 3120, 2753)])
def test_modinv_known_values(a: int, n: int, expected: int) -> None:
    assert modinv(a, n) == expected


@pytest.mark.parametrize("a, n", [(3, 7), (7, 40), (17, 3120), (5, 12)])
def test_modinv_property(a: int, n: int) -> None:
    assert (a * modinv(a, n)) % n == 1


def test_modinv_raises_when_not_coprime() -> None:
    with pytest.raises(ValueError):
        modinv(2, 4)
