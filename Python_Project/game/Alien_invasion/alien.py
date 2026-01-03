import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    def __init__(self, ai):
        super().__init__()
        self.setting = ai.settings1
        self.screen = ai.screen
       

        self.image = pygame.image.load('/Users/kelvin/myrepo/Python Project/new0.bmp') # Load the alien image and set its rect attribute.
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

       # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width 
        self.rect.y = self.rect.height
        
       # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        self.screen_rect = self.screen.get_rect()
        if self.rect.right >= self.screen_rect.right or self.rect.left <= 0:
            return True

    def update(self):
        """Move the alien right or left."""
        self.x += (self.setting.alien_speed * self.setting.fleet_direction)
        self.rect.x = self.x

