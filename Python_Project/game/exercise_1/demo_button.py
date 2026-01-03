import pygame.font
import pygame

class Demo_button:
    def __init__(self, demo1, msg):
        self.screen = demo1.window
        self.screen_rect = demo1.window.get_rect()
        self.button_width = 200
        self.button_height = 50
        self.button_color = (0, 255, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        self.rect = pygame.Rect((0,0, self.button_width, self.button_height))
        self.rect.center = self.screen_rect.center
        self._demo_text(msg)


    def _demo_text(self, msg):
        self.msg_image = self.font.render(msg, True, self.text_color, self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center


    def draw_button(self):
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

