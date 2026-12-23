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
