import sys
import pygame
from rain_image import Drop

class Rain:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.height1 = 1280
        self.width1 = 800
        self.height1 = self.screen.get_rect().height
        self.width1 = self.screen.get_rect().width
        self.drop = Drop(self)
        self.rain = pygame.sprite.Group()
        self._create_drops()
        pygame.display.set_caption('RAIN DROPS')

    def run(self):
        while True:
             self._check_events()
             self.update_rain_drop()
             self._update_screen()
            

    def _create_drops(self):
        drop = Drop(self)
        rain_width,rain_height = drop.rect.size
        available_space_x = self.width1 - (2 * rain_width)
        number_drops_x = available_space_x // (2 * rain_width)
       
    
        available_space_y = (self.height1 - (3 * rain_height))
        number_rows = available_space_y // (2 * rain_height)

        for drop_rows in range(number_rows):
            for drop_number in range(number_drops_x):
                self._create_rains(drop_number, drop_rows)

    
    def _create_rains(self, drop_number, drop_rows):
            drop = Drop(self)
            rain_width,rain_height = drop.rect.size
            drop.x = rain_width + 2 * rain_width * drop_number
            drop.rect.x = drop.x
            drop.rect.y = rain_height + 2 * rain_height * drop_rows
            self.rain.add(drop)

    
    def  drop_top(self):
         for rain in self.rain.sprites():
              rain.check_down_edge()
        
    
    # def _check_rain_drops(self):
    #     for rain in self.rain.sprites():
    #         if rain.check_edges():
    #             self._change_fleet_direction()


    # def _change_fleet_direction(self):
    #     for rain in self.rain.sprites():
    #         rain.rect.y += self.drop.rain_down_speed
    #     self.drop.rain_direction *= -1

    def update_rain_drop(self):
         for rain in self.rain.sprites():
              rain.rect.y += self.drop.rain_speed
         self.drop_top()
         

    def _check_events(self): 
        for r in pygame.event.get():
                if r.type == pygame.QUIT:
                    sys.exit()

                if r.type == pygame.KEYDOWN:
                    self._check_keydown_events(r)

    def _check_keydown_events(self,r): 
                if r.key == pygame.K_q: # press q to quit the game
                   sys.exit()
        

    def _update_screen(self):
            pygame.display.flip()
            self.screen.fill((255, 255, 255))
            self.rain.draw(self.screen)

if __name__ == '__main__':
    rd = Rain()
    rd.run()