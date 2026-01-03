from random import choice as pikabu


class Lottery:
    def __init__(self):
     self.choice = (1,2,3,4,5,6,7,8,9,10,'kelvin', 'kerry', 'chidubuem', 'henry', 'angel',)

    def ourchoice(self):
       lottery = pikabu(self.choice)
       return lottery

msg = Lottery()
#print(f'Any ticket matching these 4 numbers or letters wins a prize:')
#for _ in range(4):
   #print(msg.ourchoice())

    
    