"""This is a refactoring of original store_oop.py"""

from core.store import Store


def main() -> None:
    base_stock = {"Milk": 3, "Soda": 6, "Butter": 4}

    # Test get_stock
    store_test = Store("Store test", base_stock)
    assert store_test.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, (
        "It must be equal"
    )
    assert store_test.get_stock() == store_test.warehouse.stock, "It must be equal"

    # Test negative stock
    try:
        Store("Negative Store", {"Soda": -5})
        assert False, "negative store_negative must raise an ValueError"
    except ValueError:
        pass
    # Test stock 0
    try:
        Store("Cero stock Store", {"Bread": 0})
        assert False, "Cero stock store must raise an ValueError"
    except ValueError:
        pass

    # Test stock isolation for each Store
    store1 = Store("Store 1", base_stock)
    store2 = Store("Store 2", base_stock)

    assert store1.get_stock() == store2.get_stock(), "Must be equal"
    assert store1.restock("Soda", 2), "Return False instead True"
    assert store1.get_stock() == {"Milk": 3, "Soda": 8, "Butter": 4}, "It must be equal"
    assert store2.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}

    # Test restock method

    store3 = Store("Store 3", base_stock)

    assert store3.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store3.restock("Milk", 0) is False
    assert store3.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store3.restock("Soda", -1) is False
    assert store3.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store3.restock("Milk") is True
    assert store3.get_stock() == {"Milk": 4, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store3.restock("Butter", 3) is True
    assert store3.get_stock() == {"Milk": 4, "Soda": 6, "Butter": 7}, "It must be equal"

    # Test sell

    store4 = Store("Store 4", base_stock)

    assert store4.sell("Milk", 0) is False
    assert store4.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store4.sell("Milk", -1) is False
    assert store4.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store4.sell("Milk", 4) is False
    assert store4.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store4.sell("Bread", 5) is False
    assert store4.get_stock() == {"Milk": 3, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store4.sell("Milk") is True
    assert store4.get_stock() == {"Milk": 2, "Soda": 6, "Butter": 4}, "It must be equal"
    assert store4.sell("Butter", 2) is True
    assert store4.get_stock() == {"Milk": 2, "Soda": 6, "Butter": 2}, "It must be equal"
    assert store4.sell("Milk", 2) is True
    assert store4.get_stock() == {"Soda": 6, "Butter": 2}, "It must be equal"

    print("All integration tests passed successfully")


if __name__ == "__main__":
    main()
