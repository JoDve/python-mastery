""" This module defines Warehouse Class and its methods """

class Warehouse:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        self.stock:dict[str, int] = {} if stock is None else stock.copy()
        for value in self.stock.values():
            if value <= 0:
                raise ValueError

    def add_stock(self, product: str, quantity: int = 1) -> bool:
        ''' Method to add products stock to warehouse '''
        if quantity <= 0:
            return False
        self.stock.setdefault(product, 0)  # Check if the product exists or add with a value of 0
        self.stock[product] += quantity  # add quantity to the product
        return True

    def remove_stock(self, product: str, quantity: int = 1) -> bool:
        ''' Method to remove product stock from warehouse'''
        current = self.stock.get(product)
        if quantity <= 0 or current is None:
            return False
        elif current < quantity:
            return False
        self.stock[product] = max(0, self.stock[product] - quantity)
        if self.stock[product] == 0:
            del self.stock[product]
        return True

    def total_units(self) -> int:
        return sum(self.stock.values())

    def __repr__(self) -> str:
        return f"Warehouse(stock={self.stock})"
