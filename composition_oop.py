''' Composition test: has-a vs. is-a'''

class Inventory:
    def __init__(self, items: dict[str, int] | None = None) -> None:
        self.items: dict[str, int] = {} if items is None else items.copy()

    def add_item(self, item: str, quantity: int = 1) -> bool:
        if quantity <= 0:
            return False
        self.items[item] = self.items.setdefault(item, 0) + quantity
        return True

    def remove_item(self, item, quantity: int = 1) -> bool:
        if self.items.get(item) is None:
            return False
        if quantity <= 0 or self.items[item] < quantity:
            return False
        self.items[item] -= quantity
        if self.items[item] == 0:
            del self.items[item]
        return True

    def total_items(self) -> int:
        return sum(self.items.values())

    def __repr__(self) -> str:
        return f'Inventory(items={self.items!r})'

class Character:
    def __init__(self, name: str, hp: int)-> None:
        self.name = name
        self.hp = hp
        self.inventory = Inventory()



ch = Character('Raw', 100)
ch1 = Character('test', 12)
assert ch.inventory.items == {}  , 'ch.inventory must be {}'

ch.inventory.add_item('money', 10)
assert ch.inventory.items == {'money': 10}, "ch.inventory.items['money'] must be 10"

ch.inventory.add_item('Sword', 1)
assert ch.inventory.items['Sword'] == 1, 'ch must have 1 sword item'

assert ch.inventory.remove_item('aasd', 1) is False, 'remove item must be False'

ch.inventory.remove_item('money', 9)
assert ch.inventory.items['money'] == 1, 'money must be 1 '

assert ch.inventory.remove_item('money', 1) is True, 'remove money must be False'

assert ch.inventory.remove_item('money', 1) is False, 'remove money must be False'