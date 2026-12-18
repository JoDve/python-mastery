# List of errors
# 1. super().__init__ and Local Scope vs. Instance Attributes
# supper().__init__ simply runs parent's initialization logic
# 2. Comparison & Boundary Bugs (< vs. <=, clamping, reserved operators)
# 3. Mutable default Arguments & External Aliasing
# 4. Single Responsibility Principle (SRP) & Silent Failure
# 5. Invalid __repr__ Constructor Syntax
# 6. Incomplete Test, Regressions & False Positives

# Implement two classes: Warehouse and store


class Warehouse:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        self.stock: dict[str, int] = (
            {} if stock is None else stock.copy()
        )  # generate a copy dictionary for each instance

    def add_stock(self, product: str, quantity: int = 1) -> bool:
        """Method to add products stock to warehouse"""
        if quantity <= 0:
            return False
        self.stock.setdefault(
            product, 0
        )  # Check if the product exists or add with a value of 0
        self.stock[product] += quantity  # add quantity to the product
        return True

    def remove_stock(self, product: str, quantity: int = 1) -> bool:
        """Method to remove stock from warehouse"""
        current = self.stock.get(product)
        if current is None or current < quantity or quantity <= 0:
            return False
        self.stock[product] = max(0, self.stock[product] - quantity)
        if self.stock[product] == 0:
            del self.stock[
                product
            ]  # Delete product from warehouse if the quantity is 0
        return True

    def total_units(self) -> int:
        """Method to calculate total units of warehouse"""
        return sum(self.stock.values())

    def __repr__(self) -> str:
        return f"Warehouse(stock={self.stock})"


class Store:
    def __init__(self, name: str, stock: dict[str, int] | None = None) -> None:
        self.name = name
        self.warehouse = Warehouse(
            stock
        )  # Call the warehouse class and store as attribute

    def restock(self, product: str, quantity: int = 1) -> bool:
        """Method to restore stock for warehouse"""
        return self.warehouse.add_stock(
            product, quantity
        )  # call add_stock method from stock(warehouse) attribute

    def sell(self, product: str, quantity: int = 1) -> bool:
        """Method to sell stock from warehouse"""
        return self.warehouse.remove_stock(
            product, quantity
        )  # call remove method from stock(warehouse) attribute

    def __str__(self) -> str:  # Print for users
        return f"{self.name} - Total units: {self.warehouse.total_units()}"

    def __repr__(self) -> str:  # Print for developers
        return f"Store(name={self.name!r}, stock={self.warehouse.stock})"


# Test class Warehouse's method
ware = Warehouse()
assert ware.add_stock("Milk", 1), "add_stock return False instead True"
assert ware.total_units() == 1, "Must be 1 or raise an error"
assert not ware.remove_stock("Milk", 5), "remove return True instead False"
assert not ware.remove_stock("Milk", 0), "remove return True instead False"
assert not ware.remove_stock("Bread", 2), "remove return True instead False"
assert ware.remove_stock("Milk", 1), "remove return False instead True"
assert ware.total_units() == 0, "total_units() must be 0 or raise an error"
assert "Milk" not in ware.stock, "return False instead True"
assert not ware.remove_stock("Milk", 1), "Return True instead False"
assert not ware.remove_stock("Milk", -2), "Return True instead False"
assert "Milk" not in ware.stock, "return False instead True"
assert not ware.add_stock("Milk", -2), "return True instead False"
assert ware.total_units() == 0, "total_units() must be 0 or raise an error"
assert repr(ware) == "Warehouse(stock={})"

ware1 = Warehouse()
assert ware1.total_units() == 0, "Must be 0 or raise an error"
assert not ware1.remove_stock("Milk", 1), "return True instead False"
assert ware1.add_stock("Bread", 3), "return False instead True"
assert ware1.add_stock("Butter"), "return False instead True"
assert ware1.remove_stock("Bread"), "return False instead True"
assert repr(ware1) == "Warehouse(stock={'Bread': 2, 'Butter': 1})"

# Test for store class if the stock dict is unique for each instance
stor = Store("24/24")
stor1 = Store("24/360")

assert stor.restock("soda", 2), "Return False instead True"
assert stor1.restock("soda", 1), "Return False instead True"
assert stor1.warehouse.stock.get("soda") == 1, "stock must be 1"
assert stor.warehouse.stock.get("soda") == 2, "stock must be 2"
assert stor.warehouse.total_units() == 2, "total_units must be 2 or raise an error"
assert stor1.warehouse.total_units() == 1, "total_units must be 1 or raise an error"

# Test each class Store's method
stor2 = Store("24/7")

# Test restock
assert stor2.warehouse.total_units() == 0, "total_untis must be 0 or raise an error"
assert not stor2.restock("Milks", 0), "restock return True instead False"
assert stor2.restock("Milks", 3), "Return False instead True"
# Test sell
assert not stor2.sell("Milks", 0), "Return True instead False"
assert not stor2.sell("Milks", 5), "Return True instead False"
assert stor2.sell("Milks", 1), "Return False instead True"
assert stor2.warehouse.total_units() == 2, (
    "total_units of stor2.stock must be 2 or raise an error"
)
assert str(stor2) == f"{stor2.name} - Total units: {stor2.warehouse.total_units()}"
assert repr(stor2) == f"Store(name={stor2.name!r}, stock={stor2.warehouse.stock})"

# Test started_stock
started_stock = {"Milk": 2, "Bread": 1, "Butter": 3, "Cookie": 3}
ste1 = Store("mana", started_stock)
ste2 = Store("leas", started_stock)
assert ste1.warehouse.stock == started_stock, "it must be equal"
assert ste2.warehouse.stock == started_stock, "it must be equal"
assert ste1.restock("Milk", 3), "return False instead True"
assert ste1.warehouse.stock != ste2.warehouse.stock, "return False instead True"
assert ste2.restock("Bread"), "return False instead True"
assert ste2.warehouse.stock.get("Bread") == 2, "it must be 2 or raise an error"
assert ste2.sell("Cookie"), "Return False instead True"
assert ste2.warehouse.stock.get("Cookie") == 2, "it must be 2 or raise an error"
