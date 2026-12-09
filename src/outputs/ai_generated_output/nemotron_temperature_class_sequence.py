class TemperatureDisplay:
    def __init__(self):
        self._displayedCelsius: float = 0.0  # private attribute

    def refresh(self) -> None:
        # According to sequence diagram, this method should call sensor.readCelsius()
        # and assign the result to self._displayedCelsius, but no sensor reference
        # is present in the class diagram; this is an inconsistency.
        pass


class TemperatureSensor:
    def __init__(self):
        self._currentCelsius: float = 0.0  # private attribute

    def readCelsius(self) -> float:
        return self._currentCelsius