import pygame

class Rectangle:
       def __init__(self, demo1):
              self.screen = demo1.window
              self.screen_rect = demo1.window.get_rect()
              self.target_width = 30
              self.target_height = 50
              self.target_speed = 2
              self.target_color = (0, 0, 255)

              self.rect = pygame.Rect((0,0, self.target_width,self.target_height))
              self.rect.midright = self.screen_rect.midright

       def update(self):
            self.rect.y += self.target_speed
            self._check_edges()

       def _check_edges(self):
            if self.rect.top <= 0 or self.rect.bottom >= self.screen_rect.bottom:
                 self.target_speed *= -1

       def positon_target(self):
            self.rect.midright = self.screen_rect.midright
            self.rect.y
    
       def draw_target_bullet(self):
        pygame.draw.rect(self.screen, self.target_color, self.rect)
