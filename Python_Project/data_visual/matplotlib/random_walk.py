from random import choice

class Random_walk:
    def __init__(self, num_points = 5000):
        """Initialize attributes of a walk."""
        self.num_points = num_points
 
       
        # All walks start at (0, 0).
        self.x_value = [0]
        self.y_value = [0]

    
    def fill_work(self):
      """Calculate all the points in the walk."""
      
      # Keep taking steps until the walk reaches the desired length
      while len(self.x_value) < self.num_points:
            self.get_xstep()
            self.get_ystep()
         
           # Decide which direction to go and how far to go in that direction.
           # Reject moves that go nowhere.
            if self.x_steps == 0 or self.y_steps == 0:
              continue

           # Calculate the new position
            self.new_positon()    
    
    def get_xstep(self):
        self.x_direction = choice([1,-1])
        self.x_distance = choice([0,1,2,3,4,5,6,7,8])
        self.x_steps = self.x_distance * self.x_direction  

    def get_ystep(self):
        self.y_direction = choice([1,-1])
        self.y_distance = choice([0,1,2,3,4,5,6,7,8])
        self.y_steps = self.y_distance * self.y_direction

    def new_positon(self):
        x = self.x_value[-1] + self.x_steps
        y = self.y_value[-1] + self.y_steps
        self.x_value.append(x)
        self.y_value.append(y)
    





           


           
       