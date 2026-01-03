import sys
import pygame
class Exercise:

    def __init__(self):

        pygame.init()
        self.window = pygame.display.set_mode((1280, 800))
        self.head = pygame.display.set_caption('This is a demo')
    

    def demo(self):
        while True:
            self._check_event()

            self._update_screen()

    def _check_event(self):
        for d in pygame.event.get():
                if d.type == pygame.QUIT:
                    sys.exit()
                if d.type == pygame.KEYDOWN:
                     print(d)

   


    def _update_screen(self):
            pygame.display.flip()
            self.window.fill((255, 255, 255))
        
            
        
if __name__ == '__main__':
    demo1 = Exercise()
    demo1.demo()