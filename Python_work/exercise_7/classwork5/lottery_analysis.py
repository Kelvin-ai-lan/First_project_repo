import lottery

my_ticket = [1,5,'kelvin', 9]
analysis = lottery.Lottery()

print("Lottery Betting Slip")
print('--------------------')

print('Your Ticket numbers:')
for i, num in enumerate(my_ticket,):
   print(f'Number {i+1} : {num}')

for i in range(4):
   Drawn_number = analysis.ourchoice()
   print(f'\nDraw {i+1} :  {Drawn_number}')
   if Drawn_number in my_ticket:
      print(f'Result: Correct Score - {Drawn_number} is in your ticket!')
   else:
      print(f'Result: failed - {Drawn_number} is not in your ticket.')

print('\n------------------')
print('End of betting slip')
    


   
