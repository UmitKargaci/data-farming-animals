"""Chicken sınıfı"""
from farm.animal import Animal

class Chicken(Animal):
    """Tavuk ya da horoz"""

    def __init__(self, gender):
        super().__init__()
        self.gender = gender
        self.eggs = 0

    def talk(self):
        """Cinsiyete göre ses döndürür"""
        if self.gender == "female":
            return "cluck cluck"
        return "cock-a-doodle-doo"

    def feed(self):
        """Besler, dişiyse 2 yumueta üretir"""
        super().feed()
        if self.gender == "female":
            self.eggs += 2
