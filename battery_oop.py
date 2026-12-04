# List of errors
# 1. super().__init__ and Local Scope vs. Instance Attributes
# supper().__init__ simply runs parent's initialization logic
# 2. Comparison & Boundary Bugs (< vs. <=, clamping, reserved operators)
# 3. Mutable default Arguments & External Aliasing
# 4. Single Responsibility Principle (SRP) & Silent Failure
# 5. Invalid __repr__ Constructor Syntax
# 6. Incomplete Test, Regressions & False Positives

'''Battery & Power System'''
# Implement 3 classes: 'Device', 'EcoDevice' and 'PowerBank'

class Device:
    def __init__(self, brand: str, battery: int) -> None:
        self.brand = brand
        # Verify if the battery is between 0 and 100 or set a default value.
        if battery >= 100:
            self.battery = 100
        elif battery <= 0:
            self.battery = 0
        else:
            self.battery = battery

    def drain(self, amount: int) -> None:
        '''A method to drain device '''
        if amount <= 0:
            return
        self.battery = max(0, self.battery - amount)

    def charge(self, amount: int) -> bool:
        ''' A method to charge device'''
        if amount <= 0:
            return False
        self.battery = min(100, self.battery + amount)
        return True

    def is_on(self) -> bool:
        ''' A method to check if device is on'''
        if self.battery > 0:
            return True
        return False

    def __str__(self) -> str: # print for users
        return f'{self.brand} ({self.battery}%)'

    def __repr__(self) -> str: # print for developers
        return f"Device(brand={self.brand!r}, battery={self.battery})"

class EcoDevice(Device): # Set EcoDevice derive from Device class
    def __init__(self, brand: str, battery: int, power_saver: int) -> None:
        super().__init__(brand, battery)
        self.power_saver = power_saver

    def drain(self, amount: int) -> None:
        ''' A method to drain EcoDevice'''
        if amount <= 0:
            return
        # Calculate drain of EcoDevice, if the amount is less than power_saver do nothing.
        amount = max(0 ,amount - self.power_saver)
        super().drain(amount)

    def __str__(self) -> str:
        return f'{self.brand} ({self.battery}%, Saver: {self.power_saver})'

    def __repr__(self) -> str:
        return f"EcoDevice(brand={self.brand!r}, battery={self.battery}, power_saver={self.power_saver})"

class PowerBank(Device): # Set PowerBank derive from Device class
    def __init__(self, brand: str, battery: int, output_power: int)-> None:
        super().__init__(brand, battery)
        self.output_power = output_power

    def recharge_other(self, target: Device) -> bool:
        ''' A method to recharge other device from PowerBank '''
        if self.output_power <= 0 or self.battery < self.output_power:
            return False
        target.charge(self.output_power) # Charge to target device
        super().drain(self.output_power) # Drain battery of  PowerBank
        return True

    def __str__(self) -> str:
        return f'{self.brand} ({self.battery}%, Output: {self.output_power}%)'

    def __repr__(self) -> str:
        return f"PowerBank(brand={self.brand!r}, battery={self.battery}, output_power={self.output_power})"

########## Device ############
dev = Device('Kai', 85)

# Test Device's charge method
assert dev.charge(19), 'charge return False instead True'
assert not dev.charge(0), 'charge return True instead False'
assert dev.charge(120), 'charge return False instead True'
assert dev.battery == 100, 'battery must be 100'
dev.drain(0)
assert dev.battery == 100, 'battery must be 100'
dev.drain(-10)
assert dev.battery == 100, 'battery must be 100'

# Test Device's drain method
dev.drain(5)
assert dev.battery == 95, 'battery must be 95'
dev.drain(120)
assert dev.battery == 0, 'battery must be 0'

# Test Device's is_on method
assert not dev.is_on(), 'is_on return True instead True'
assert dev.charge(1), 'Return False instead True'
assert dev.is_on(), 'is_on return True'
assert str(dev) == 'Kai (1%)'
assert repr(dev) == "Device(brand='Kai', battery=1)"

############# EcoDevice ##############
# Test EcoDevice's drain method
eco = EcoDevice('Econi', 50, 10)
eco.drain(10)
assert eco.battery == 50, 'battery must be 50'
eco.drain(50)
assert eco.battery == 10, 'battery must be 10'
eco.drain(30)
assert eco.battery == 0, 'battery must be 0'

# Test Device's is_on and charge methods inherit correct
assert eco.is_on() == False, 'is_on return True instead False'
assert eco.charge(120), 'charge return False instead True'
assert eco.battery == 100, 'Battery must be 100'
assert eco.is_on(), 'is_on return False instead True'
assert str(eco) == 'Econi (100%, Saver: 10)'
assert repr(eco) == "EcoDevice(brand='Econi', battery=100, power_saver=10)"

############# EcoDevice ##############
# Test EcoDevice's drain method
pbank = PowerBank('PwrBk', 25, 15)
dev_test = Device('DevT', 50)

# Test PowerBank's recharge_other method and inherit Device's charge method
assert pbank.recharge_other(dev_test), 'recharge_other return False instead True'
assert dev_test.battery == 65, 'battery must be 65'
assert pbank.battery == 10, 'battery must be 10'
assert not pbank.recharge_other(dev_test), 'recharge_other return True instead False'
assert dev_test.battery == 65, 'battery must be 65'
assert pbank.battery == 10, 'battery must be 10'
assert pbank.charge(5), 'Charge return False instead True'
assert pbank.battery == 15,'battery must be 15'

# Test Device's is_on method inherit correct
assert pbank.is_on(), 'is_on return False instead True'
assert pbank.recharge_other(dev_test), 'recharge_other return False instead True'
assert pbank.is_on() == False, 'is_on return True instead False'
assert pbank.battery == 0, 'battery must be 0'
assert str(pbank) == 'PwrBk (0%, Output: 15%)'
assert repr(pbank) == "PowerBank(brand='PwrBk', battery=0, output_power=15)"