"""
Доработайте класс `Vehicle`
"""

from abc import ABC
from homework_05.exceptions import LowFuelError, NotEnoughFuel

class Vehicle(ABC):
    weight = 0
    started = False
    fuel = 0
    fuel_consumption = 0

    def __init__(self, weight, fuel, fuel_consumption):
        self.weight = weight
        self.fuel = fuel
        self.fuel_consumption = fuel_consumption

    def start(self):
        """
        Запустить двигатель, 
        при нехватке топлива сгенерить исключение LowFuelError        
        """
        if not self.started :
            if self.fuel > 0 :
                self.started = True
            else:
              raise LowFuelError("Low Fuel")

    def move(self, distance):
        """
        1. Проверка остатка топлива при планировании поездки на distance
        2. Вычислить остаток топлива при проезде на дистанцию distance если топлива достаточно
        3. Инициировать исключение NotEnoughFuel если расчеты покажут нехватку топлика для проезда на дистанцию
        """
        if distance / self.fuel_consumption <= self.fuel :
            self.fuel = self.fuel - distance / self.fuel_consumption
        else :
            raise NotEnoughFuel("Not anough fuel")