""" This module defines Warehouse Class and its methods """

class Warehouse:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        self.stock:dict[str, int] = {} if stock is None else stock.copy()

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

if __name__ == "__main__":
    print("Warehouse test are running")
    # Test class Warehouse's method
    ware = Warehouse()
    assert ware.add_stock('Milk', 1), 'add_stock return False instead True'
    assert ware.total_units() == 1, 'Must be 1 or raise an error'
    assert not ware.remove_stock('Milk', 5), 'remove return True instead False'
    assert not ware.remove_stock('Milk', 0), 'remove return True instead False'
    assert not ware.remove_stock('Bread', 2), 'remove return True instead False'
    assert ware.remove_stock('Milk', 1), 'remove return False instead True'
    assert ware.total_units() == 0, 'total_units() must be 0 or raise an error'
    assert 'Milk' not in ware.stock, 'return False instead True'
    assert not ware.remove_stock('Milk', 1), 'Return True instead False'
    assert not ware.remove_stock('Milk', -2), 'Return True instead False'
    assert 'Milk' not in ware.stock, 'return False instead True'
    assert not ware.add_stock('Milk', -2), 'return True instead False'
    assert ware.total_units() == 0, 'total_units() must be 0 or raise an error'
    assert repr(ware) == 'Warehouse(stock={})'

    ware1 = Warehouse()
    assert ware1.total_units() == 0, 'Must be 0 or raise an error'
    assert not ware1.remove_stock('Milk', 1), 'return True instead False'
    assert ware1.add_stock('Bread', 3), 'return False instead True'
    assert ware1.add_stock('Butter'), 'return False instead True'
    assert ware1.remove_stock('Bread'), 'return False instead True'
    assert repr(ware1) == "Warehouse(stock={'Bread': 2, 'Butter': 1})"

    print("Warehouse test are passing")