# Build a BankAcoount class with full type hints
# and no print() call inside the methods:
from logging import raiseExceptions

class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        self.owner = owner
        if initial_balance < 0:
            raise ValueError('Initial balance cannot be negative')
        self._balance = float(initial_balance)

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self._balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or self._balance < amount:
            return False
        self._balance -= amount
        return True

    def __str__(self) -> str:
        return f'{self.owner} - Balance: ${self._balance:.2f}'

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, initial_balance={self._balance})"

# Test create an instance with default balance value (0.0)
acc = BankAccount('Raul')
assert acc.balance == 0.0, 'balance must be 0.0'

# Test start with negative balance
try:
    BankAccount('Julie', -23)
    assert False, 'Excepted ValueError for negative initial balance'
except ValueError:
    pass

# Test create an instance with a valid value and BankClass' methods
acc1 = BankAccount('Antonie', 123)
assert acc1.balance == 123.0, 'balance must be 123'
assert not acc1.deposit(-1), 'return True instead False'
assert acc1.balance == 123.0, 'balance must be 123'
assert acc1.deposit(7), 'return False instead True'
assert acc1.balance == 130.0, 'balance must be 130'
assert not acc1.deposit(0), 'return True instead False'
assert acc1.balance == 130.0, 'balance must be 130'
# test withdraw
assert not acc1.withdraw(0), 'return True instead False'
assert acc1.balance == 130.0, 'balance must be 130'
assert not acc1.withdraw(-1), 'return True instead False'
assert acc1.balance == 130.0, 'balance must be 130'
assert not acc1.withdraw(140), 'return True instead False'
assert acc1.balance == 130.0, 'balance must be 130.0'
assert acc1.withdraw(130), 'return False instead True'
assert acc1.balance == 0.0, 'balance must be 0.0'
assert not acc1.withdraw(10), 'return True instead False'
assert acc1.balance == 0.0, 'balance must be 0.0'

# Test change ._balance attribute
try:
    acc1.balance = 999
    assert False, 'Expected AttributeError when assigning to balance'
except AttributeError:
    pass
assert acc1.balance == 0.0, 'balance must be 0.0'

# Test str and repr method
assert str(acc1) == 'Antonie - Balance: $0.00'
assert repr(acc1) == "BankAccount(owner='Antonie', initial_balance=0.0)"
