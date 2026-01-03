fav_pizzas = ["Cheese", "Peperonni", "Mushroom"]
#using for loop
#for fav_pizza in fav_pizzas:
 #   print(f'{fav_pizza} is one of my favourite pizza')
#print("\n I really love pizza\n")

#Animals = ["Parrot", "Eagle", "Falcon"]
#for animal in Animals:
#    print(f'{animal} is a bird')
#print("\nAll of them are birds")


friend_fav_pizza = fav_pizzas[:]
fav_pizzas.append("Meat Ball")
friend_fav_pizza.append("Extra Cheese")
print("My Favourite Pizzas are:\n")
for pizza in fav_pizzas:
    print(pizza)
print("\nMy friend's favourite pizza are:\n")
for friend_pizza in friend_fav_pizza:
    print(friend_pizza)