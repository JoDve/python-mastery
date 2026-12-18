import pytest

from bank_oop import BankAccount


def test_create_account() -> None:
    acc = BankAccount('Raul')
    assert acc.balance == 0.0


# Test start with negative balance
def test_negative_balance() -> None:
    with pytest.raises(ValueError):
        BankAccount('Julie', -23)


# Test balance encapsulation
def test_balance() -> None:
    acc = BankAccount('Antonie', 123)
    assert acc.balance == 123.0
    with pytest.raises(AttributeError):
        acc.balance = 150
    assert acc.balance == 123.0


# Test deposit method
def test_deposit() -> None:
    acc = BankAccount('Wilbert', 10)
    assert acc.deposit(-1) is False
    assert acc.balance == 10.0
    assert acc.deposit(10.0) is True
    assert acc.balance == 20.0
    assert acc.deposit(0) is False
    assert acc.balance == 20.0


# Test withdraw method
def test_withdraw() -> None:
    acc = BankAccount('Mari', 100)
    assert acc.withdraw(-1) is False
    assert acc.balance == 100.0
    assert acc.withdraw(0.0) is False
    assert acc.balance == 100.0
    assert acc.withdraw(140.0) is False
    assert acc.balance == 100.0
    assert acc.withdraw(50.0) is True
    assert acc.balance == 50.0
    assert acc.withdraw(50.0) is True
    assert acc.balance == 0.0
    assert acc.withdraw(10) is False
    assert acc.balance == 0.0


# test __str__ method
def test_str() -> None:
    acc = BankAccount('Antonie', 100)
    assert str(acc) == "Antonie - Balance: $100.00"


# test __repr__ method
def test_repr() -> None:
    acc = BankAccount('Michael', 100)
    assert repr(acc) == "BankAccount(owner='Michael', initial_balance=100.0)"

