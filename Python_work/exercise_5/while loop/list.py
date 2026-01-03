#new_signings = ['Tijani', 'cherki', 'Nouri']
#mancity = []

#while new_signings:
  #  current_signings = new_signings.pop()
   # print(f'Signing : {current_signings.title()}')
 #   mancity.append(current_signings)
#print("\nThe following players have joined mancity")
#for new_player in mancity:
  #message =  (f'{new_player}, welcome to mancity!')
  #print(message.title())


# removing multiple instances of items in list
# removing default name
user = ['user', 'lota', 'junior', 'user', 'peter', 'user']
print(user)
# we have to remove all the default in this list
# using while loop
while 'user' in  user:
   user.remove('user') # use the method .remove() to remove an item from a list
print(user)
  
