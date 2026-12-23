"""Animal sınıfı"""

class Animal:
    """Tüm hayvanların ortak sınıfı"""

    def __init__(self):
        self.energy = 0

    def feed(self):
        """Hayvanı besler, energy 1 artar"""
        self.energy += 1
