kerry = {'first name': 'kerry', 'last name': 'Oluchukwu', 'age': 21, 'city': 'lagos'}
#print(kerry['first name'])
#print(kerry['last name'])
#print(kerry['age'])
#print(kerry['city'])

# name of friend and favouite number

#print(f'daniel, favourite number: {friends_fav_numbers["daniel"]}\n')
#print(f'ella, favourite number: {friends_fav_numbers["ella"]}\n')
#print(f'chisom, favourite number: {friends_fav_numbers["chisom"]}\n')
#print(f'Rachel, favourite number: {friends_fav_numbers["rachel"]}\n')
#print(f'dayo, favourite number: {friends_fav_numbers["dayo"]}\n')



# Glossary

dictionary = {'assignment':'It gives the value of a parameter', 'for loop': 'It loops through a list of values', 'print': 'it shows the output of the code', 'comment': 'it does not affect the program, it is use for explantion of code', 'method': 'It ties to the object usually starts with a dot' }
#print(f'Assignment: {dictionary["assignment"]}\n')
#print(f'For loop: {dictionary['for loop']}\n')
#print(f'Print: {dictionary["print"]}\n')
#print(f'Comment: {dictionary["comment"]}\n')

 #Glossary continuation
for diction,meaning in dictionary.items():
   print(f'{diction} : {meaning}')
 


# looping through a dictionary

google_account = {'User name': 'isk3lvin',
                  'First name': 'kelvin',
                  'Last name':  'elochukwu',}
#for name, user in google_account.items():
   # print(f'{name}: {user}')

user_names = {'daniel': 'egbon999', 'christopher': 'mbappe567', 'bolu': 'uniop909'}
names = ['kelvin', 'daniel', 'bolu']
for name in set(sorted(user_names.keys())): # using sort function
    print(f'Hi {name},')
    if name in names:
       print(f'{name}, your username is {user_names[name]}')
    else:
        print("Sorry your user name doesn't exist")


#user_names = {'daniel': 'egbon999', 'christopher': 'mbappe567', 'bolu': 'uniop909'}
#names = ['kelvin', 'daniel', 'bolu']

#print('These are their user names:\n')
#for name in set(user_names.values()): # value() method shows only the value of the key and the set() shows the nonrepitive keys and values in a list or dictionary
 #   print(name)

 
 # rivers
#rivers = {'egypt': 'nile', 'nigeria': 'niger and benue', 'ghana': 'otope'}
#for river in rivers.keys():
 #   print(f'The {rivers[river]} river runs through {river}\n')
#print('names of country:\n')
#for river in rivers.keys():
 #   print(f'{river}\n') 
#print('names of the rivers:\n')
#for river in rivers.values():
 #   print(f'{river}\n') 

# Favourite languages
fav_languages = {'daniel': 'javascript', 'nosa': 'javascipt', 'Dennis': 'C', 'Ejanla': 'rust', 'chris': 'javascript'}
names = ['kelvin', 'daniel', 'gerald', 'nosa', 'chris', 'tolu', 'bike', 'dayo']


for name,language in fav_languages.items():
    print(f'{name} : {language}')

for name in names:
    if name in fav_languages.keys():
        print(f'Thank you {name} for choosing a poll')
    else:
       print(f'hello {name}, you should choose a poll')
    








