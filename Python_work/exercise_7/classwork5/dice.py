from random import randint as dick

class Die:
    def __init__(self):
    
     self.sides = 100
    
    def roll_die(self):
       rand_num  = dick(1,self.sides)
       return rand_num

msg = Die()
# roll the dice between 1 and 6 ten times
#for _ in range(10):
 #  print(msg.roll_die)

ms = [msg.roll_die() for _ in range(10)]
print(f'The rolls of 100 dice 10 times are: {ms}')