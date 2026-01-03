import sys
import pygame
from time import sleep
from demo_stat import Demo_stat
from rectangle import Rectangle
from demo_image import Rocket
from demo_bullet import Demo_Bullet
from demo_button import Demo_button
class Exercise:

    def __init__(self):

        pygame.init()
        self.window = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.window_rect = self.window.get_rect()
        self.height = 1280
        self.width = 800
        self.height = self.window.get_rect().height
        self.width = self.window.get_rect().width
        self.head = pygame.display.set_caption('This is a demo')
        self.text = Demo_button(self, 'Play')
        self.stats = Demo_stat()
        self.rocket = Rocket(self)
        self.target = Rectangle(self)
        self.demo_bullets = pygame.sprite.Group()

    def demo(self):
        while True:
            self._check_event()
            if self.stats.demo_game_active:      
               self.rocket.update()
               self._update_demo_bullet()
               self.target.update()
               self.target_missed()
            self._update_screen()
    
    def target_missed(self):
          if len(self.demo_bullets) > 3:
               self.stats.demo_game_active = False
               self.demo_bullets.empty()
               self.rocket.position_rocket()
               self.target.positon_target()
               sleep(0.5)

    def _update_demo_bullet(self):
          self.demo_bullets.update()
          for demo_bullets1 in self.demo_bullets.copy():
                if demo_bullets1.rect.right >= self.window_rect.right:
                      self.demo_bullets.remove(demo_bullets1)

    def _check_event(self):
        for d in pygame.event.get():
                if d.type == pygame.QUIT:
                    sys.exit()
                elif d.type == pygame.KEYDOWN:
                     self._check_event_down(d)
                elif d.type == pygame.KEYUP:
                     self._check_event_up(d)
                elif d.type == pygame.MOUSEBUTTONDOWN:
                      dmouse = pygame.mouse.get_pos()
                      self._click_button(dmouse)              

    def _check_event_down(self,d):
                    if d.key == pygame.K_UP:
                        self.rocket.movement_up = True
                    elif d.key == pygame.K_DOWN:
                        self.rocket.movement_down = True
                    # elif d.key == pygame.K_RIGHT:
                    #     self.rocket.movement_right = True 
                    # elif d.key == pygame.K_LEFT:
                    #     self.rocket.movement_left = True   
                    elif d.key == pygame.K_SPACE:
                          self._fire_demo_bullets() 
                    elif d.key == pygame.K_q:
                      sys.exit()

    def _click_button(self, dmouse):
          button_click = self.text.rect.collidepoint(dmouse)
          if button_click and not self.stats.demo_game_active:
                self.stats.demo_game_active = True
                self.demo_bullets.empty()
                self.rocket.position_rocket()
                self.target.positon_target()
            

    def _check_event_up(self,d):
                   if d.key == pygame.K_UP:
                        self.rocket.movement_up = False
                   elif d.key == pygame.K_DOWN:
                        self.rocket.movement_down = False
                #    elif d.key == pygame.K_RIGHT:
                #         self.rocket.movement_right = False
                #    elif d.key == pygame.K_LEFT:
                #         self.rocket.movement_left = False
    
    def _fire_demo_bullets(self):
          if len(self.demo_bullets) < 4:
            self.new_demo_bullets = Demo_Bullet(self)
            self.demo_bullets.add(self.new_demo_bullets)
    

                
    def _update_screen(self):
            self.window.fill((255, 255, 255))
            self.target.draw_target_bullet()
            self.rocket.draw()
            for self.demo_bullets1 in self.demo_bullets.sprites():
                  self.demo_bullets1.draw_demo_bullet()
            
            if not self.stats.demo_game_active:
                  self.text.draw_button()
            pygame.display.flip()
           

if __name__ == '__main__':
    demo1 = Exercise()
    demo1.demo()



