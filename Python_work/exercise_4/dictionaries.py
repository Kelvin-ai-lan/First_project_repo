#kelvin = {'age': 21, 'sex': 'male', 'DOB': '20/07/2004', 'Genotype': 'AA', 'Blood group': 'O+'}#type: ignore
#print(kelvin['age'])
#print(kelvin['sex'])
#print(kelvin['DOB'])
#print(kelvin['Genotype'])
#print(kelvin['Blood group'])

#age = kelvin['age']
#print(f'\nmy name is kelvin i am {age} years old')

#kelvin['Secondary School'] = 'Higher ground academy'
#kelvin['university'] = 'Covenant university'
#print(kelvin)

#kelvin = {'age': 21}
#print(kelvin['age'])


#kelvin['sex'] = 'male'
#kelvin['DOB'] = '20/07/2004'
#kelvin['Genotype'] = 'AA'
#kelvin['Blood Group'] = 'O+'
#kelvin ['Secondary School'] = 'Higher Ground Academy'
#kelvin ['College'] = 'Covenant University'

#print(kelvin)

#for name in kelvin:
#    print(name.title())'

# modifying value in a dictionary
#kelvin['age'] = '22'

#print(f'my age is {kelvin['age']}')

# Transformers
#print('These are the transformers:')
#name = ['Optimos prime','Bumble Bee','Rax','Megatron\n']
#for transform in name:
 #print(transform)


#Optimos_prime = {}
#Bumble_Bee = {}
#Rax = {}
#Megatron = {}

#Optimos_prime['Gigantoid'] = 'Truck'
#Bumble_Bee['Gigantoid'] = 'Car'
#Rax['Gigantoid'] = 'Motorcycle'
#Megatron['Gigantoid'] = 'Jet'



#Trans_Optimos_prime = {}
#Trans_Bumble_Bee = {}
#Trans_Rax = {}
#Trans_Megatron = {}

#Trans_Optimos_prime['Truck'] = 'Gigantoid'
#Trans_Bumble_Bee['Car'] = 'Gigantoid'
#Trans_Rax['MotorCycle'] = 'Gigantoid'
#Trans_Megatron['Jet'] = 'Gigantoid'

#if 'Optimos prime' in name:
 #   print(f"I am {name[0].title()}, i am the leader of the Autobots, i am a {Trans_Optimos_prime['Truck']}, and i transform into a {Optimos_prime['Gigantoid']}.")

#if 'Bumble Bee' in name:
 #   print(f"I am {name[1].title()}, i am a skilled warrior, i am a {Trans_Bumble_Bee['Car']}, and i transform into a {Bumble_Bee['Gigantoid']}.")

#if 'Rax'in name:
 #   print(f"I am {name[2].title()}, i am.. what am i again ?, anyway  i am a {Trans_Rax['MotorCycle']} too right, and i transform into a {Rax['Gigantoid']}, yh")

#if 'Megatron' in name:
 #   print(f"I am {name[3].title()}, i am the arch nemesis of {name[0].title()}, i am a {Trans_Megatron['Jet']}, and i transform into a {Megatron['Gigantoid']}.")
#else:
    #print("What the fuck is happening right now")

#robot_1 = {'name': 'Optimus prime', 'age': 'unknown', 'race': 'prime', 'Planet': 'cybertron', 'Aillias': 'Natural Born leader', 'Ability1': 'transform into a truck', 'Ability2': 'Shoot death rays', 'Ability3' : 'uses a long sword'}
#robot_2 = {'name': 'Bumble Bee', 'age': 'unknown', 'race': 'auto bots', 'Planet': 'cybertron', 'Allias': 'mini devil', 'Ability1': 'transform into a sport car', 'Ability2': 'shoot beam rays','Ability3' : 'uses a dagger'}
#robot_3 = {'name': 'Rax', 'age': 'unknown', 'race': 'auto bots', 'Planet': 'cybertron', 'Allias': 'Party boy', 'Ability1': 'transform into a motorcycle', 'Ability2': 'shoot beams rays','Ability3' : 'uses a knuckle'}
#robot_4 = {'name': 'Megatron', 'age': 'unknown', 'race': 'death bots', 'Planet': 'cybertron', 'Allias': ' '
#'', 'Ability1': 'transform into a jet', 'Ability2': 'shoot death ray','Ability3' : 'uses his minions'}
#travel = [robot_1['Ability1'], robot_2['Ability1'], robot_3['Ability1'], robot_4['Ability1']]
#battle = [robot_1['Ability2'], robot_2['Ability2'], robot_3['Ability2'], robot_4['Ability2']]




#print(f'My name is {robot_1['name']}, i come from planet {robot_1['Planet']}\n')
#if robot_1['Ability1']  in travel:
   # print(f'I {travel[0]}\n')
#else:
 #   print(f'I {robot_1["Ability2"]}\n')


#print(f'My name is {robot_2['name']}, i come from planet {robot_2['Planet']}\n')
#if robot_2['Ability1']  in travel:
 #   print(f'I {travel[1]}\n')
#else:
 #   print(f'I {robot_2["Ability2"]}\n')

#print(f'My name is {robot_3['name']}, i come from planet {robot_3['Planet']}\n')
#if robot_3['Ability1']  in travel:
 #   print(f'I {travel[2]}\n')
#else:
 #   print(f'I {robot_3["Ability2"]}\n')

#print(f'My name is {robot_4['name']}, i come from planet {robot_4['Planet']}\n')
#if robot_4['Ability1']  in travel:
 #   print(f'I {travel[3]}\n')
#else:
#   print(f'I {robot_4["Ability2"]}\n')




#Example

#alien_0 = {'x_position': 0, 'y_position': 25, 'speed': 'medium'}
#print(f"Original position: {alien_0['x_position']}")
# Move the alien to the right.
# Determine how far to move the alien based on its current speed.
#if alien_0['speed'] == 'slow':
# x_increment = 1
#elif alien_0['speed'] == 'medium':
# x_increment = 2
#else:
 # This must be a fast alien.
# x_increment = 3
# The new position is the old position plus the increment.
#2 alien_0['x_position'] = alien_0['x_position'] + x_increment
#print(f"New position: {alien_0['x_position']}")


#deleting dictionaries
#del robot_1['name']
#del robot_1['age']
#print(robot_1)

#footballer = {'position1': 'winger',
 #             'position2': 'defender',
  #            'position3': 'midfielder',
   #           }

#fav_position = footballer['position1']
#print(f'my favouite position is a {fav_position}')




# using  get() method to get a default value

#footballer = {'position1': 'winger','position2': 'defender','position3': 'midfielder'}

#default = footballer.get('position4')
#print(default)

#users = {'kelvin': 'Male',
   #      'Mary': 'Female',
  #       'kerry': 'male',
 #        'jessica': 'female'}
#for user, users_gender in users.items():
    #print(f'{user} : {users_gender}')
    #gender = users_gender.title()
    #while gender in users:
        #if users[user] == 'Male':
         #   print('\nThese are the list of Males:\n')
        #if users[user] == 'Female':
           # print('\nThese are the list of Females:\n')

users = {'kelvin': 'Male',
         'Mary': 'Female',
         'kerry': 'male',
         'jessica': 'female',
         }
#for user in users:
 #   users[user] = users[user].title()
#print('\nThese are the list of Males:\n')
#for user, gender in users.items():
 #   if gender == 'Male':
  #    print(user)
#print('\nThese are the list of Females:\n') 
#for user, gender in users.items():
 #  if gender == 'Female':
  #    print(user)



#This code might not work



#print("\nThese are the list of Males:")  
#print("\nThese are the list of Females:") 
#for user, gender in users.items():
 #   gender = gender.title()
  #  if gender == 'Male':
   #   print(f'{user} is Male')
    #elif gender == 'Female':
     #   print(f'{user} is Male')


Males = []
Females = []

for user, gender in users.items():
    gender = gender.title()
    if gender == 'Male':
       Males.append(user)
    elif gender == 'Female':
        Females.append(user)
print("\nThese are the list of Males:") 
for user in Males:
    print(user)
print("\nThese are the list of Females:") 
for user in Females:
    print(user)



    
















































