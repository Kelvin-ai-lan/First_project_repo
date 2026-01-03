class Gamestats:
    def __init__(self, ai):
        """Initialize statistics."""
        self.settings = ai.settings1 
        self.reset_stats()
        self.high_score = 0 # High score should never be reset.
        
        # Start Alien Invasion in an active state.
        self.game_active = False


    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ship_left = self.settings.ship_limit 
        self.score = 0
        self.level = 1