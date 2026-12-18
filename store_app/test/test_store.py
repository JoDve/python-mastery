import pytest
from core.store import Store


@pytest.fixture
def store_instance() -> Store:
    return Store("Current Store", {"Milk": 3, "Butter": 4, "Bread": 3})


class TestStore:
    def test_negative(self) -> None:
        with pytest.raises(ValueError):
            Store("Current Store", {"Bread": -1})

    def test_store_stock(self) -> None:
        store1 = Store("Store 1", {"Bread": 1})
        store2 = Store("Store 2")
        assert store1.get_stock() == {"Bread": 1}, "It must be True"
        assert store1.get_stock() != store2.get_stock(), "Return False instead True"
        assert store2.warehouse.total_units() == 0, "Return False instead True"
        assert store1.warehouse.total_units() == 1, "Return False instead True"

    def test_started_stock(self) -> None:
        started_stock = {"Milk": 2, "Bread": 1, "Butter": 3, "Cookie": 3}
        store1 = Store("Store 1", started_stock)
        store2 = Store("Store 2", started_stock)
        assert store1.get_stock() == store2.get_stock(), "Return False instead True"
        assert store1.restock("Milk", 2) is True
        assert store1.get_stock() == {
            "Milk": 4,
            "Bread": 1,
            "Butter": 3,
            "Cookie": 3,
        }, "Return False instead True"
        assert store2.get_stock() == {
            "Milk": 2,
            "Bread": 1,
            "Butter": 3,
            "Cookie": 3,
        }, "Return False instead True"
        assert store2.sell("Butter", 3) is True
        assert store2.get_stock() == {"Milk": 2, "Bread": 1, "Cookie": 3}

    def test_restock(self, store_instance: Store) -> None:
        current = store_instance
        assert current.get_stock() == {"Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.restock("Soda", 1) is True
        assert current.get_stock() == {"Soda": 1, "Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.restock("Bread", 0) is False
        assert current.get_stock() == {"Soda": 1, "Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.restock("Soda", -4) is False
        assert current.get_stock() == {"Soda": 1, "Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )

    def test_sell(self, store_instance: Store) -> None:
        current = store_instance
        assert current.get_stock() == {"Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.sell("Eggs") is False
        assert current.get_stock() == {"Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.sell("Milk", 6) is False
        assert current.get_stock() == {"Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.sell("Milk", 0) is False
        assert current.get_stock() == {"Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.sell("Milk", -1) is False
        assert current.get_stock() == {"Milk": 3, "Butter": 4, "Bread": 3}, (
            "It must be equal"
        )
        assert current.sell("Milk", 2) is True
        assert current.get_stock() == {"Milk": 1, "Butter": 4, "Bread": 3}
        assert current.sell("Butter", 4) is True
        assert current.get_stock() == {"Milk": 1, "Bread": 3}, "It must be equal"

    def test_str(self, store_instance: Store) -> None:
        current = store_instance
        assert str(current) == "Current Store - Total units: 10"

    def test_repr(self, store_instance: Store) -> None:
        current = store_instance
        assert (
            repr(current)
            == "Store(name='Current Store', stock={'Milk': 3, 'Butter': 4, 'Bread': 3})"
        )
