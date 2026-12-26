import pytest

from quantum_rsa_lab.classical.modular_arithmetic import gcd


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (48, 18, 6),
        (100, 25, 25),
        (17, 13, 1)
    ]
)
def test_gcd(a: int, b: int, expected: int) -> None:
    assert gcd(a, b) == expected