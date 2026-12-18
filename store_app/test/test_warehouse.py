import pytest
from core.warehouse import Warehouse


@pytest.fixture
def warehouse_instance() -> Warehouse:
    return Warehouse({"Bread": 4, "Butter": 5, "Milk": 6})


class TestWarehouse:
    def test_negative(self) -> None:
        with pytest.raises(ValueError):
            Warehouse({"Milk": -4})

    def test_cero(self) -> None:
        with pytest.raises(ValueError):
            Warehouse({"Milk": 0})

    def test_add_stock(self, warehouse_instance: Warehouse) -> None:
        current = warehouse_instance
        assert current.stock == {"Bread": 4, "Butter": 5, "Milk": 6}, (
            "Return False instead True"
        )
        assert current.add_stock("Butter", 5) is True
        assert current.stock == {"Bread": 4, "Butter": 10, "Milk": 6}, (
            "Return False instead True"
        )
        assert current.add_stock("Bread", -1) is False
        assert current.stock == {"Bread": 4, "Butter": 10, "Milk": 6}, (
            "Return False instead True"
        )
        assert current.add_stock("Bread", 0) is False
        assert current.stock == {"Bread": 4, "Butter": 10, "Milk": 6}, (
            "Return False instead True"
        )

    def test_remove_stock(self, warehouse_instance: Warehouse) -> None:
        current = warehouse_instance
        assert current.stock == {"Bread": 4, "Butter": 5, "Milk": 6}, "It must be equal"
        assert current.remove_stock("Milk", 3) is True
        assert current.stock == {"Bread": 4, "Butter": 5, "Milk": 3}, "It must be equal"
        assert current.remove_stock("Bread", 0) is False
        assert current.stock == {"Bread": 4, "Butter": 5, "Milk": 3}, "It must be equal"
        assert current.remove_stock("Bread", -3) is False
        assert current.stock == {"Bread": 4, "Butter": 5, "Milk": 3}, "It must be equal"
        assert current.remove_stock("Bread", 4) is True
        assert current.stock == {"Butter": 5, "Milk": 3}, "It must be equal"

    def test_repr(self, warehouse_instance: Warehouse) -> None:
        current = warehouse_instance
        assert repr(current) == "Warehouse(stock={'Bread': 4, 'Butter': 5, 'Milk': 6})"
