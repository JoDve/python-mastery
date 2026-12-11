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

