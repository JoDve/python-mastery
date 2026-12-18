# Create the class Thermostat with its methods (controls room's temperature)
class Thermostat:
    def __init__(
        self,
        room: str,
        min_temp: float = 16.0,
        max_temp: float = 30.0,
        temperature: float = 22.0,
    ) -> None:
        if (
            room.isspace() or room == ""
        ):  # if room is whitespace or empty raise ValueError
            raise ValueError("Room cannot be empty or Whitespace")
        if (
            min_temp >= max_temp
        ):  # If min_temp is grater than or equal to max_temp raise ValueError
            raise ValueError("Temp_min cannot be greater than max_temp")

        self.room = room
        self._min_temp = float(min_temp)
        self._max_temp = float(max_temp)
        if (
            temperature < min_temp or temperature > max_temp
        ):  # Evaluate if temperature is within min_temp and max_temp
            raise ValueError("temperature must be between min_temp and max_temp")
        self.temperature = temperature

    @property  # read temperature value
    def temperature(self) -> float:
        return self._temperature

    @temperature.setter  # write temperature value
    def temperature(self, value: float) -> None:
        value = float(value)
        if (
            self._min_temp > value or self._max_temp < value
        ):  # Evaluate if value is within min_temp and max_temp
            raise ValueError("Value must be between min_temp and max_temp")
        self._temperature = value

    @property  # read min_temp value
    def min_temp(self) -> float:
        return self._min_temp

    @property  # read max_temp value
    def max_temp(self) -> float:
        return self._max_temp

    def increase(self, degrees: float) -> bool:
        if degrees <= 0:
            return False
        self._temperature = min(
            self._max_temp, self._temperature + degrees
        )  # Clamping value with a min value
        return True

    def decrease(self, degrees: float) -> bool:
        if degrees <= 0:
            return False
        self._temperature = max(
            self._min_temp, self._temperature - degrees
        )  # Clamping value with a max value
        return True

    def __str__(self) -> str:
        return f"{self.room}: {self._temperature}C (Range: {self._min_temp}C - {self._max_temp}C)"

    def __repr__(self) -> str:
        return f"Thermostat(room={self.room!r}, min_temp={self._min_temp}, max_temp={self._max_temp}, temperature={self._temperature})"
