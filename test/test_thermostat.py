import pytest
from pytest import fixture

from thermostat_oop import Thermostat

@pytest.fixture
def current_thermostat() -> Thermostat:
    return Thermostat("current_thermostat")

class TestThermostat():

    def test_new_thermostat(self) -> None:
        with pytest.raises(ValueError): # Try created a new instance with room empty
            current_1 = Thermostat('')
            assert False, "current_1 must not be created"

        with pytest.raises(ValueError): # Try
            current_2 = Thermostat('   ')
            assert False, "current_2 must not be created"

        with pytest.raises(ValueError):
            current_3 = Thermostat('current_3', min_temp=22.0, max_temp=21.0, temperature=21.0)
            assert False, "current_3 must not be created"

        with pytest.raises(ValueError):
            current_4 = Thermostat('current_3', min_temp=30.0, max_temp=30.0, temperature=30.0)
            assert False, "current_4 must not be created"

        with pytest.raises(ValueError):
            current_5 = Thermostat('current_3', min_temp=24.0, max_temp=30.0, temperature=23.0)
            assert False, "current_5 must not be created"

        with pytest.raises(ValueError):
            current_6 = Thermostat('current_3', min_temp=21.0, max_temp=30.0, temperature=31.0)
            assert False, "current_6 must not be created"

    def test_current_thermostat(self,current_thermostat) -> None:
        thermo = current_thermostat
        assert thermo.room == "current_thermostat", "room must be current_thermostat"
        assert thermo.temperature == 22.0, "It must be 22.0"
        assert thermo.min_temp == 16.0, "It must be 16.0"
        assert thermo.max_temp == 30.0, "It must be 30.0"


    def test_set_temperature(self, current_thermostat) -> None:
        thermo = current_thermostat

        thermo.temperature = 29.0
        assert thermo.temperature == 29.0, "It must be 29.0"

        with pytest.raises(ValueError): # change temperature attribute above to max_temp
            thermo.temperature = 31
        assert thermo.temperature == 29.0, "It must be 29.0"

        with pytest.raises(ValueError): # change temperature attribute below to min_temp
            thermo.temperature = 15.0
        assert thermo.temperature == 29.0, "It must be 29.0"

        with pytest.raises(AttributeError): # attempt change min_temp
            thermo.min_temp = 15
        assert thermo.min_temp == 16.0, "It must be 16.0"

        with pytest.raises(AttributeError): # attempt change max_temp
            thermo.max_temp = 32.0
        assert thermo.max_temp == 30.0, "It must be 30.0"

    def test_increase_temperature(self, current_thermostat) -> None:
        thermo = current_thermostat
        assert thermo.temperature == 22.0, "It must be 22.0"
        assert thermo.max_temp == 30.0, "It must be 30.0"
        assert thermo.increase(0) is False
        assert thermo.increase(-1) is False
        assert thermo.temperature == 22.0, "It must be 22.0"
        assert thermo.increase(5) is True
        assert thermo.temperature == 27.0, "It must be 27.0"
        assert thermo.increase(5) is True
        assert thermo.temperature == 30.0, "It must be 30.0"

    def test_decrease_temperature(self, current_thermostat) -> None:
        thermo = current_thermostat
        assert thermo.temperature == 22.0, "It must be 22.0"
        assert thermo.min_temp == 16.0, "It must be 16.0"
        assert thermo.decrease(0) is False
        assert thermo.decrease(-1) is False
        assert thermo.temperature == 22.0, "It must be 22.0"
        assert thermo.decrease(1) is True
        assert thermo.temperature == 21.0, "It must be 21.0"
        assert thermo.decrease(10) is True
        assert thermo.temperature == 16.0, "It must be 16.0"

    def test_str(self, current_thermostat) -> None:
        thermo = current_thermostat
        assert str(thermo) == "current_thermostat: 22.0C (Range: 16.0C - 30.0C)"

    def test_repr(self, current_thermostat) -> None:
        thermo = current_thermostat
        assert repr(thermo) == "Thermostat(room='current_thermostat', min_temp=16.0, max_temp=30.0, temperature=22.0)"