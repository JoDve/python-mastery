"""A simple test of OOP and special methods"""


# Create the parent class: 'Character'
class Character:
    def __init__(self, name: str, hp: int):
        self.hp = hp
        self.name = name

    def take_damage(self, damage: int) -> None:
        """A simple method to take damage"""
        if damage <= 0:
            return
        self.hp = max(0, self.hp - damage)

    def is_alive(self) -> bool:
        """A simple method to determine if the character is alive"""
        return self.hp > 0

    def __str__(self) -> str:  # Return a user-facing string of basic stats of a player
        """__str__ method specific for character"""
        return f"{self.name} - {self.hp} HP"

    def __repr__(self) -> str:  # Return a dev-facing string form of basic attributes
        return f"Character(name='{self.name}', hp={self.hp})"


# Define the Character's child: Warrior
class Warrior(Character):
    def __init__(self, name: str, hp: int, armor: int):
        super().__init__(name, hp)
        self.armor = armor

    def take_damage(self, damage: int) -> None:
        """A modify method to take damage for warrior"""
        if damage > 0:
            reduce_damage = max(
                0, damage - self.armor
            )  # Reduce damage in base of the armor
            super().take_damage(
                reduce_damage
            )  # call the Character's method to take damage in base on the reduce_damage.

    def __str__(self) -> str:
        """A special __str__ method specific for warrior"""
        return f"{self.name} - {self.hp} HP - {self.armor} AC"

    def __repr__(self) -> str:
        """A special __repr__ method specific for warrior"""
        return f"Warrior(name='{self.name}', hp={self.hp}, armor={self.armor})"


# Define the Character's child: Archer
class Archer(Character):
    def __init__(self, name: str, hp: int, arrows: int) -> None:
        super().__init__(name, hp)
        self.arrows = arrows

    def shoot(self, target: Character) -> bool:
        """A simple method to take_damage for archer"""
        if self.arrows > 0:
            self.arrows -= 1
            target.take_damage(
                15
            )  # Call the Character's method to take damage to (target).
            return True
        return False

    def __str__(self) -> str:
        """A special __str__ method specific for archer"""
        return f"{self.name} - {self.hp} HP - {self.arrows} AR"

    def __repr__(self) -> str:
        """A special __repr__ method specific for archer"""
        return f"Archer(name='{self.name}', hp={self.hp}, arrows={self.arrows})"


arch = Archer("Leo", 100, 5)
war = Warrior("Darius", 120, 5)

arch.shoot(war)
assert war.hp == 110, "war.hp must be 110"

arch.shoot(war)
assert war.hp == 100, "war.hp must be 100"

war1 = Warrior("Jua", 40, 10)
war1.take_damage(50)
assert war1.hp == 0, "war1.p must be 0"

arch1 = Archer("Eoin", 50, 2)
war2 = Warrior("Bel", 20, 5)
arch1.shoot(war2)
arch1.shoot(war2)
assert war2.hp == 0, "war2.hp must be 0"
assert arch1.arrows == 0, "arch1.arrows must be 0"

print(arch)
print(war)
print([arch, war])
