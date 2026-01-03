import pygame
from pygame.sprite import Sprite

class Drop(Sprite):
    def __init__(self, rd):
        super().__init__()
        self.screen = rd.screen
        self.rain_speed = 8
        self.rain_down_speed = 10
        self.rain_direction = 1
     
        # self.screen_rect = rd.screen.get_rect()

        self.image = pygame.image.load('/Users/kelvin/myrepo/Python Project/rain_drop.bmp')
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)


    def check_down_edge(self):
        """Return True if alien is at edge of screen."""
        self.screen_rect = self.screen.get_rect()
        if self.rect.bottom >= self.screen_rect.bottom:
            self.rect.top = self.screen_rect.top
    
       
    # def update(self):
    #     """Move the alien right or left."""
    #     self.y += self.rain_speed
    #     self.rect.y = self.y # type: ignore
        
