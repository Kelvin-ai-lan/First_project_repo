# using input function() to get the user's information
#name = input("Enter your name:")
#print(f'Hello {name}!')

#print('I will ask you this once')
#name = input('what is your name:')
#print(f'Hello {name}')
#name = input('what is your name:')
#name += ', i will ask you this once'
#print(f'Hello {name} \t')

#prompt = "If you share your name, we can personalize the messages you see."
#prompt += "\nWhat is your first name? "
#name = input(prompt)
#print(f'Hello {name}')

#age = input("What is your age:")
#print(f'you are {age} years old')
#print(age)

#print('Your age will determine whether you will watch this movie\n')
#age = input("What is your age?")
#age = int(age)
#if age > 18:
 #   print("you can come in!")
#else:
 #   print("I am sorry wait till you are older")

users = {'kelvin': 'Male',
         'Mary': 'Female',
         'kerry': 'Male',
         'jessica': 'female',
         }
Male = []
Female = []
user_name = input('Enter your name:')
user_gender = ('Enter your gender:')
message = input(user_gender)
message = message.lower()
for user, gender in users.items():
    gender = gender.title()
    if gender == 'Male':
       Male.append(user.title())
    elif gender == 'Female':
        Female.append(user.title())
     
if message == 'male':
   Male.append(user_name.title())
   print(f'You are added to the boys:\n{Male}')
elif message == 'female':
    Female.append(user_name.title())
    print(f'You are added to the girls:\n{Female}')
else:
    print('Are you gay')
    



