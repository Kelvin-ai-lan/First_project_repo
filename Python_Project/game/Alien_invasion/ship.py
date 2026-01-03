import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    '''A class that manages the ship'''
    def __init__(self, ai):
        '''Iniitialize the ship and sets it starting point'''
        super().__init__()
        self.screen = ai.screen # The ship screen is assigned with the game screen to have access to all of the game methods
        self.screen_rect = ai.screen.get_rect() # The ship screen rect is assigned with the game screen rect so that the ship will be in the game screen
        self.settings = ai.settings1 # obtain the game settings
    

        # load the ship image and get its rect

        self.image = pygame.image.load('/Users/kelvin/myrepo/Python Project/pilot.bmp')
        self.image = pygame.transform.scale(self.image,(60, 60))
        self.rect = self.image.get_rect()

        # Start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom

        # store a decimal value for the ship horizontal position
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False
        


    def update_ship(self):
        '''Update the ship's position based on movement flags.'''
        # Update the ship's x value, not the rect.
        if self.moving_right == True and self.rect.right < self.screen_rect.right: # if the key is moving right
            self.x += self.settings.ship_speed
            
        if self.moving_left == True and self.rect.left > 0: # if the key is moving left
            self.x -= self.settings.ship_speed

        # update rect object from ship.x
        self.rect.x = self.x  #type: ignore

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)


    

    
    
    
    
