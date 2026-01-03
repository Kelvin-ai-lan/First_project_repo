name1 = {'name':
        'john',
        'animal':
        'parrot',
        }
name2 = {'name':
        'junior',
        'animal':
        'dog',
        }
name3 = {'name':
        'garfield',
        'animal':
        'cat',
        }
pets = [name1,name2,name3]

#for pet in pets:
#    print(pet)
for names1 in name1.keys():
    print(f'{names1} : {name1[names1]}\n')
for names2 in name2.keys():
    print(f'{names2} : {name2[names2]}\n')
for names3 in name3.keys():
    print(f'{names3} : {name3[names3]}\n')