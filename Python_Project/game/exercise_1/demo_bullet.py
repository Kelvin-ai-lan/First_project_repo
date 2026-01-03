import pygame
from pygame.sprite import Sprite

class Demo_Bullet(Sprite):

    def __init__(self, demo1):
        super().__init__()
        self.window = demo1.window
        self.demo_bullet_speed = 1
        self.demo_bullet__height = 3
        self.demo_bullet_width = 9
        self.demo_bullet_color = (230, 0, 0)
      
        self.rect = pygame.Rect((0,0, self.demo_bullet_width, self.demo_bullet__height))
        self.rect.midright = demo1.rocket.rect.midright

    def update(self):
        self.rect.x +=  self.demo_bullet_speed 

    def draw_demo_bullet(self):
        pygame.draw.rect(self.window, self.demo_bullet_color, self.rect)