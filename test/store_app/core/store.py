""" This module defines the Store Class and its methods """
from core.warehouse import Warehouse

class Store:
    def __init__(self,name: str, stock: dict[str, int] | None = None)-> None:
        self.name = name
        self.warehouse = Warehouse(stock)

    def restock(self, product: str, quantity: int = 1) -> bool:
        ''' Method that restocks a product'''
        return self.warehouse.add_stock(product, quantity)


    def sell(self, product: str, quantity: int = 1) -> bool:
        ''' Method that sells a product'''
        return self.warehouse.remove_stock(product, quantity)


    def __str__(self) -> str:
        return f'{self.name} - Total units: {self.warehouse.total_units()}'

    def __repr__(self) -> str:
        return f"Store(name={self.name!r}, stock={self.warehouse.stock})"

if __name__ == "__main__":
    print("Store test are running")

    stor = Store('24/24')
    stor1 = Store('24/360')

    assert stor.restock('soda', 2), 'Return False instead True'
    assert stor1.restock('soda', 1), 'Return False instead True'
    assert stor1.warehouse.stock.get('soda') == 1, 'stock must be 1'
    assert stor.warehouse.stock.get('soda') == 2, 'stock must be 2'
    assert stor.warehouse.total_units() == 2, 'total_units must be 2 or raise an error'
    assert stor1.warehouse.total_units() == 1, 'total_units must be 1 or raise an error'

    # Test each class Store's method
    stor2 = Store('24/7')

    # Test restock
    assert stor2.warehouse.total_units() == 0, 'total_untis must be 0 or raise an error'
    assert not stor2.restock('Milks', 0), 'restock return True instead False'
    assert stor2.restock('Milks', 3), 'Return False instead True'
    # Test sell
    assert not stor2.sell('Milks', 0), 'Return True instead False'
    assert not stor2.sell('Milks', 5), 'Return True instead False'
    assert stor2.sell('Milks', 1), 'Return False instead True'
    assert stor2.warehouse.total_units() == 2, 'total_units of stor2.stock must be 2 or raise an error'
    assert str(stor2) == '24/7 - Total units: 2'
    assert repr(stor2) == "Store(name='24/7', stock={'Milks': 2})"

    # Test started_stock
    started_stock = {'Milk': 2, 'Bread': 1, 'Butter': 3, 'Cookie': 3}
    ste1 = Store('mana', started_stock)
    ste2 = Store('leas', started_stock)
    assert ste1.warehouse.stock == started_stock, 'it must be equal'
    assert ste2.warehouse.stock == started_stock, 'it must be equal'
    assert ste1.restock('Milk', 3), 'return False instead True'
    assert ste1.warehouse.stock != ste2.warehouse.stock, 'return False instead True'
    assert ste2.restock('Bread'), 'return False instead True'
    assert ste2.warehouse.stock.get('Bread') == 2, 'it must be 2 or raise an error'
    assert ste2.sell('Cookie'), 'Return False instead True'
    assert ste2.warehouse.stock.get('Cookie') == 2, 'it must be 2 or raise an error'

    print("Store test are passing")

