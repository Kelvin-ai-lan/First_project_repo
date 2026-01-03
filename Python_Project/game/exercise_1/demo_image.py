import pygame

class Rocket: 

    def __init__(self, ai):
        self.window = ai.window
        self.window_rect = ai.window.get_rect()

        self.image = pygame.image.load('/Users/kelvin/myrepo/Python Project/rocket_ship.bmp')
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = self.window_rect.bottomleft

        self.movement_up = False
        self.movement_down = False
        # self.movement_right = False
        # self.movement_left = False

    def update(self):
        if self.movement_up and self.rect.top > 0:
            self.rect.y -= 2
        
        if self.movement_down and self.rect.bottom < self.window_rect.bottom:
            self.rect.y += 2

        # if self.movement_right and self.rect.right < self.window_rect.right:
        #     self.rect.x += 2
        
        # if self.movement_left and self.rect.left > 0:
        #     self.rect.x -= 2
        
    def position_rocket(self):
        self.rect.bottomleft = self.window_rect.bottomleft
        self.rect.y
    
    def draw(self):
        self.window.blit(self.image, self.rect)

