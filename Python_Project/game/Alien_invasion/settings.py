class Settings:
    '''A class to store all Settings for Alien Invasion game'''
    def __init__(self):
        
       # screen settings
       self.screen_height = 1280
       self.screen_width = 800
       self.bg_color = (255, 255, 255)
    

       # bullet settings
       self.bullets_allowed = 20
       self.bullet_width = 3000
       self.bullet_height = 15
       self.bullet_color = (230, 0, 0)
       self.bullet_speed = 20   
        
     
        
       # alien settings
       self.alien_speed = 1.0
       self.fleet_down_speed = 1
       self.fleet_direction = 1   # fleet_direction of 1 represents right; -1 represents left.
    

       # ship settings
       self.ship_limit = 2
       self.ship_speed = 1.5
       
       
        # How quickly the game speeds up
       self.speed_scale = 1.1


       # How quickly the alien point values increase
       self.alien_scale = 1.5

       self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.bullet_speed = 20   
        self.alien_speed = 2.0
        self.fleet_direction = 1   # fleet_direction of 1 represents right; -1 represents left.
        self.ship_speed = 1.5
        self.alien_points = 50 
       

    def increase_speed(self):
        """Increase speed settings and alien point values."""
        self.alien_speed *= self.speed_scale
        self.bullet_speed *= self.speed_scale
        self.ship_speed *= self.speed_scale
        self.alien_points = int(self.alien_points * self.alien_scale)
     



     