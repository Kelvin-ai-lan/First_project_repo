Players = ["Savio", "Kovacic", "Gakpo", "Bellingham",]
#deleting elements in player list
del Players[1]
del Players[2]
print("The best wingers:")
#using for loop
for player in Players:
    print(player.title())
#Adding back the elements in the list but different positions using insert fucntion
Players.insert(0,"Kovacic")
Players.insert(1,"Bellingham")
print("\nThe best midfielders:")
for player in Players[:2]:
    print(player.title())

print(Players)


    

 
    #print(f'{player.title()}, you are great baller')
    #print(f"So who is going to win the next ballon d'or {player.title()}\n")

#print("They is only going to be one")
print("\nThe first three players are:\n")
print(Players[:3])
print("\nplayers in the middle are:\n")
print(Players[0:3])
print("\nThe last three players are:\n")
print(Players[1:4])
