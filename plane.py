"""
Класс `Plane`, наследник `Vehicle`
"""
from homework_05.base import Vehicle
from homework_05.exceptions import CargoOverload

class Plane(Vehicle):
    cargo = None
    max_cargo = None
    def __init__(self, max_cargo, weight, fuel, fuel_consumption):
        self.max_cargo = max_cargo
        self.cargo = 0
        super().__init__(weight, fuel, fuel_consumption)

    def load_cargo(self, cargo):
        """
        Загрузка грузка, 
        если общий вес груза больше чем max_cargo
        генерируем исключение CargoOverload
        """
        if self.cargo + cargo <= self.max_cargo:
            self.cargo = self.cargo + cargo
        else:
            raise CargoOverload("Cargo Overload")

    def remove_all_cargo(self) -> int:
        """
        Выгрузить весь груз, 
        обнулить внутреннюю переменную cargo для экземпляра
        вернуть значени веса,что был загружен до выгрузки
        """
        tmp_cargo = self.cargo
        self.cargo = 0
        return tmp_cargo

