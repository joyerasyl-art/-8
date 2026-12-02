import pytest
from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    custom = Jar(5)
    assert custom.capacity == 5
    assert custom.size == 0

    for invalid in [-1, "12", 1.5, True]:
        with pytest.raises(ValueError):
            Jar(invalid)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪" * 12


def test_deposit():
    jar = Jar(10)
    jar.deposit(4)
    assert jar.size == 4
    jar.deposit(6)
    assert jar.size == 10

    with pytest.raises(ValueError):
        jar.deposit(1)

    with pytest.raises(ValueError):
        jar.deposit(-2)


def test_withdraw():
    jar = Jar(10)
    jar.deposit(7)
    jar.withdraw(3)
    assert jar.size == 4

    with pytest.raises(ValueError):
        jar.withdraw(5)

    with pytest.raises(ValueError):
        jar.withdraw(-1)
