import sys
from time import sleep
import pygame
from settings import Settings
from game_stats import Gamestats
from scoreboard import Score
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien
class Alieninvasion:
    '''Overall Class to manage the game assets and behaviour'''
    def __init__(self):
        ''' initialize the game and create game resourses'''
        pygame.init()
        self.settings1 = Settings()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.settings1.screen_height = self.screen.get_rect().height
        self.settings1.screen_width = self.screen.get_rect().width
        self.stats = Gamestats(self)
        self.score = Score(self)
        self.play_button = Button(self, 'Play')
        self.ship = Ship(self) # The Class ship has to access the game resources which is self as an argument and self is the instance of Alieninvasion
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        pygame.display.set_caption('Alien Invasion')
 
    def run_game(self):
        '''Start the main loop for the game'''

        while True: # Watch for keyboard and mouse
            self._check_events()
            if self.stats.game_active:
                self.ship.update_ship()
                self._update_bullet()
                self._update_alien() 
            self._update_screen()
    
    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""

        if self.stats.ship_left > 0:
        
          # Decrement ships_left, and update scoreboard.
          self.stats.ship_left -= 1
          self.score.prep_ships()
        
          # Get rid of any remaining aliens and bullets.
          self.aliens.empty()
          self.bullets.empty()
        
          # Create a new fleet and center the ship.
          self._create_fleet()
          self.ship.center_ship()
       
          # Pause.
          sleep(0.5)
        
        else:
            self.stats.game_active = False
            pygame.mouse.set_visible(True)

    
    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        screen_rect = self.screen.get_rect()
        
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit() # Treat this the same as if the ship got hit.
                break

    def _create_fleet(self):
        """Create the fleet of aliens."""
        # Create an alien and find the number of aliens in a row.
        # Spacing between each alien is equal to one alien width.
        alien = Alien(self)
        alien_width,alien_height = alien.rect.size
        available_space_x = self.settings1.screen_width - (2 * alien_width)
        number_aliens_x = available_space_x // (2 * alien_width)
       
        # Determine the number of rows of aliens that fit on the screen.
        ship_height = self.ship.rect.height
        available_space_y = (self.settings1.screen_height - (3 * alien_height) - ship_height)
        number_rows = available_space_y // (2 * alien_height)

        # Create the full fleets of aliens.
        for alien_rows in range(number_rows):
            for alien_number in range(number_aliens_x):
                self._create_aliens(alien_number, alien_rows)

    def _create_aliens(self, alien_number, alien_rows):
            alien = Alien(self)
            alien_width, alien_height = alien.rect.size
            alien.x = alien_width + 2 * alien_width * alien_number
            alien.rect.x = alien.x
            alien.rect.y = alien_height + 2 * alien_height * alien_rows
            self.aliens.add(alien)
    
    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
            
    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings1.fleet_down_speed
        self.settings1.fleet_direction *= -1

    def _update_bullet(self):
        """Check if the fleet is at an edge, then update the positions of all aliens in the fleet."""
        self.bullets.update()
        for bullet1 in self.bullets.copy():
            if bullet1.rect.bottom <= 0:
                self.bullets.remove(bullet1)
        self._check_collisions()

    def _check_collisions(self):
        # Check for any bullets that have hit aliens.
        # If so, get rid of the bullet and the alien.
        collisions = pygame.sprite.groupcollide(self.bullets,self.aliens,False,True)
    
        # Destroy existing bullets and create new fleet.
        if not self.aliens:
             self.bullets.empty()
             self._create_fleet()
             self.settings1.increase_speed()
             self.stats.level += 1
             self.score.prep_level()
        if collisions:
            for alien in collisions.values():
                self.stats.score += self.settings1.alien_points * len(alien)
            self.score.prep_score()
            self.score.show_high_score()
        return collisions  
        
    def _update_alien(self):
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens): # type: ignore
            self._ship_hit()

        # Look for aliens hitting the bottom of the screen.
        self._check_aliens_bottom() 
    
    def _check_events(self):  # method to check the event of the game
        for e in pygame.event.get():
             if e.type == pygame.QUIT:
               sys.exit()       
             elif e.type == pygame.KEYDOWN:
                 self._check_keydown_events(e)     
             elif e.type == pygame.KEYUP:
                 self._check_keyup_events(e)
             elif e.type == pygame.MOUSEBUTTONDOWN:
                 mouse_pos = pygame.mouse.get_pos()
                 self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)

        if button_clicked and not self.stats.game_active:
            self.stats.reset_stats()  # Reset the game statistics.
            self.stats.game_active = True
            self.score.prep_score()
            self.score.prep_level()
            self.score.prep_ships()

            # reset the aliens and bullets
            self.bullets.empty()
            self.aliens.empty()
           
            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()
            self.settings1.initialize_dynamic_settings() # it resets all the value back to it's original value

            # hide the cursor
            pygame.mouse.set_visible(False)
            
    def _check_keydown_events(self,e):
             if e.key == pygame.K_RIGHT:
                self.ship.moving_right = True
             elif e.key == pygame.K_LEFT:
                self.ship.moving_left = True
             elif e.key == pygame.K_SPACE:
                 self._fire_bullets()
             elif e.key == pygame.K_q: # press q to quit the game
                 sys.exit()
        
    def _check_keyup_events(self,e):
              if e.key == pygame.K_RIGHT: # press the right arrow key
                 self.ship.moving_right = False #  make the alien ship move to the right
              elif e.key == pygame.K_LEFT:
                 self.ship.moving_left = False #  make the alien ship move to the left

    def _fire_bullets(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings1.bullets_allowed:
            self.new_bullet = Bullet(self)
            self.bullets.add(self.new_bullet)
     
    def _update_screen(self): # method to update the screen and draw the ship in a specific position
        self.screen.fill(self.settings1.bg_color) # redraw the screen through each pass through the loop
        self.ship.blitme() # draw the ship image at the spectific position
        self._draw_alien_bullet()
        self.score.show_score()
        pygame.display.flip() # make the most recently drawn screen visible      
        
    def _draw_alien_bullet(self):
        for self.bullet in self.bullets.sprites():
            self.bullet.draw_bullet()
        self.aliens.draw(self.screen)

        # Draw the play button if the game is inactive.
        if not self.stats.game_active:
            self.play_button.draw_button()    

if __name__ == '__main__': # make a game instance and run the game
    ai = Alieninvasion()
    ai.run_game()



    



    
    
    
        
    




 

