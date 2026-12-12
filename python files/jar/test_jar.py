import pytest
from jar import Jar

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    jar = Jar(5)
    assert jar.capacity == 5

def test_capacity_input():
    with pytest.raises(ValueError):
        Jar(-4)

def test_str():
    jar = Jar()
    jar.deposit(3)
    assert str(jar) == '🍪🍪🍪'

def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5

    jar = Jar(3)
    with pytest.raises(ValueError):
        jar.deposit(4)

def test_withdraw():
    jar = Jar()
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size == 3

    jar = Jar()
    jar.deposit(2)
    with pytest.raises(ValueError):
        jar.withdraw(5)
