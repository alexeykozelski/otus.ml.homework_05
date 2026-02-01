"""
Объявите следующие исключения:
- LowFuelError
- NotEnoughFuel
- CargoOverload
"""
class VehicleException(Exception):
    """
    Базовый класс для всех исключений проекта
    """
    pass

class LowFuelError(VehicleException):
    """
    Docstring for LowFuelError
    """
    pass

class NotEnoughFuel(VehicleException):
    """
    Docstring for NotEnoughFuel
    """
    pass
class CargoOverload(VehicleException):
    """
    Docstring for CargoOverload
    """
    pass