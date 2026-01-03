from random import randint

class Rolldice():
    """A class representing a single die."""
    
    def __init__(self, num_points = 6):
        """Assume a six-sided die."""

        self.num_points = num_points

    def roll(self):
        """"Return a random value between 1 and number of sides."""
        return randint(1, self.num_points)
    