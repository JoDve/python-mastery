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
        ''' Method that sells a product '''
        return self.warehouse.remove_stock(product, quantity)

    def get_stock(self) -> dict[str, int]:
        ''' Method that returns the stock'''
        return self.warehouse.stock


    def __str__(self) -> str:
        return f'{self.name} - Total units: {self.warehouse.total_units()}'

    def __repr__(self) -> str:
        return f"Store(name={self.name!r}, stock={self.warehouse.stock})"