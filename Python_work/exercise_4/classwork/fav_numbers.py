fav_numbers = {'daniel':
               [1,3],
               'ella':
               [2,7],
               'chisom':
               [3,9],
               }
for name,num in fav_numbers.items():
    if name in fav_numbers:
        print(f"{name}'s favourite name is:")
        print(f'{num[0]} and {num[1]}\n')
    else:
        print('There is no name!')
    


    





#print(f'{name.title()} : {num[0],num[1]}')
    