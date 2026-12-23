"""Cow sınıfı"""
from farm.animal import Animal

class Cow(Animal):
    """İnek"""

    def __init__(self):
        super().__init__()
        self.milk = 0

    def talk(self):
        """İneğin sesini döndürür"""
        return "moo"

    def feed(self):
        """Besler ve 2 litre süt üretir"""
        super().feed()
        self.milk += 2
