#Recovering memory
#name = 'Vinicius Junior'
#remove_first_name = name.removeprefix('Vinicius')
#print (remove_first_name)



#names = []
#for name in range(3,10,2):
#    names.append(name)
#print(names)


#names = [name for name in range(3,10,2)]
#print(names)

#def full_name(other_name: str, surn_name: str, first_name: str = 'daniel',):
  #  """My name"""
 #   print(f'{first_name.title()} {surn_name.title()} {other_name.title()}')
#full_name(other_name='elochukwu',surn_name='ohanugo')

#print('Kelvin Ohanugo Elochukwu')


# no return value
#def cars(imported_cars: list[str], exported_cars: list[str]):
    #'''Transporting cars to nigeria'''
    #while imported_cars:
   #   transporting_cars = imported_cars.pop()
  #    print(f'importing {transporting_cars.title()}')
 #     exported_cars.append(transporting_cars)  
#def show_imported_cars(exported_cars: list[str], location='Nigeria'):
   # print('\nThe following cars are being exported from overseas\n')
  #  for exported_car in exported_cars:
 #     print(f'{exported_car} is being imported to {location}')
#imported_cars = ['Mercedez benz Gle 450 ', 'Lexus 600', 'Toyota Highlander 2025 platinium', 'Merecdez Benz AMG 600']
#exported_cars = []
#cars(imported_cars, exported_cars)
#show_imported_cars(exported_cars)



#def print_models(unprinted_designs: list[str], completed_models: list[str]):
# """
 #Simulate printing each design, until none are left
#Move each design to completed_models after printing.
 #"""
 #while unprinted_designs:
   # current_design = unprinted_designs.pop()
  #  print(f"Printing model: {current_design}")
 #   completed_models.append(current_design)
#def show_completed_models(completed_models:list[str]):
 #"""Show all the models that were printed."""
 #print("\nThe following models have been printed:")
 #for completed_model in completed_models:
 #   print(completed_model)
#unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
#completed_models = []
#print_models(unprinted_designs[:], completed_models)# [:] this help to copy the list unprinted_designs instead of the original list it self
#show_completed_models(completed_models)
#print(unprinted_designs)

# a function call in another function
#def cars(imported_cars):
   #exported_cars = []
   #for car in imported_cars:
  #    exported_cars.append(car)
 #  return exported_cars

#def show_imported_cars(exported_cars):
  # for car in exported_cars:
 #     print(f"{car} is being imported.")

#def main():
   #imported_cars = ['Mercedez benz Gle 450 ', 'Lexus 600', 'Toyota Highlander 2025 platinium', 'Merecdez Benz AMG 600']
  # exported_car = cars(imported_cars)
 #  show_imported_cars(exported_car)

#main()

#def show_messages(messages: list[str]):
    #'''list of messages'''
    #print(f'Messages: {messages}')
    #text_messages = ['i love python', 'how are you', 'i am fine']
#show_messages(text_messages)



#def send_messages(text_messages:list[str],sent_messages: list[str]):
    #print('\nEach text messages shown below:')
    #for unsent_messages in text_messages:
   #     print(unsent_messages)
   # while text_messages:
  #      current_messages = text_messages.pop()
 #       sent_messages.append(current_messages)
#    print(f'\nSent messages:{sent_messages}')
#text_messages = ['i love python', 'how are you', 'i am fine']
#sent_messages = []
#send_messages(text_messages[:], sent_messages)
#print(text_messages)



#names = ['kigfi66', 'jo8989', 'Lionking', 'koop', 'iosko09']
#while True:
      #name1 = input('Please enter your user name:').lower()
      #if name1 in names:
       # print('\nUser name already taken choose another one')
       # continue
      #else:
        #names.append(name1)
       # print(f'Wlecome, {name1}')
      #quit = input('\nType q to quit or c to continue:').lower()
      #if quit == 'q':
        #print(f'congrats!, your user name is already added\n')
        #print(names)
       # break
      #elif quit == 'c':
        #print(f'congrats!, your user name is already added\n')
        #print(names)
       # continue
      #else: 
         #print('Logical error')
        # break
      



#footballs = []
#def footballers_stats(footballer: str, club: str, Goals: int, Assists: int):
 #  player = {
  #  'Footballer': footballer,
   # 'Club': club,
    #'Goals':  Goals,
    #'Assists' : Assists
   #}
   #footballs.append(player)
   #print('Footballer added sucessfully!')
 
  
        
#while True:
 #   name = input('Enter footballer name:').title()
  #  club = input('Enter club:').title()
   # goal = int(input('Goals:'))
    #assists = int(input('Assists:'))
    #footballers_stats(name,club,goal,assists)
    #quit = input('\nType q to quit or c to continue:').lower()
    #if quit == 'q':
     # print('Final Footballer list:')
     # for players in footballs:
      #    print(players)
      #break
    #elif quit == 'c':
     #   continue
    #else: 
     #    print('Logical error')
      #   break

class Transformer:
    def __init__(self,prime, bumble_bee, megatron):
        self.prime = prime
        self.bumble_bee = bumble_bee
        self.megatron = megatron
        self.transformer = 'transformer'
    
    def prime_abilities(self):
        ability1 = [
        f'I am {self.prime}, i transform into a truck',
        f'I use a sword and gun',
        f'I am a {self.transformer}'
        ]
        return ability1
    
    
    
    def bumble_bee_abilities(self):
        ability2 = [
        f'I am {self.bumble_bee}, i transform into a sport car',
        f'I use double guns and a dagger',
        f'I am a {self.transformer}'
        ]
        return ability2
      
    def megatron_abilities(self):
        ability3 = [
        f'I am {self.megatron}, i transform into a military jet',
        f'I use a gun and claws',
        f'I am a {self.transformer}'
        ]
        return ability3
    
#my_transformers = Transformer('Optimus prime', 'Bumble Bee', 'Megatron')
#print('OPTIMUS PRIME')
#for p in my_transformers.prime_abilities():
 #   print(p)
#print('\nBUMBLE BEE')
#for b in my_transformers.bumble_bee_abilities():
 #   print(b)
#print('\nMEGATRON')
#for m in my_transformers.megatron_abilities():
 #   print(m)
    

       
class User:
    def __init__(self,first_name, last_name, sex, DOB):
        self.first_name = first_name
        self.last_name = last_name
        self.sex = sex
        self.DOB = DOB
        self.login_attempts = 0
    
     
    
    def describe_user(self):
        print(f'your full name is {self.first_name} {self.last_name}')
        print(f'Sex: {self.sex}')
        print(f'Date of birth: {self.DOB}')

    def increment_login_attempts(self):
        self.login_attempts += 1
        if self.login_attempts <= 5:
         print(f'you have used {self.login_attempts} login attempt')
        else:
            print('No login attempts left!')


    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f'\nThe number of login attempts is {self.login_attempts}')
        print('Please wait for 30 seconds')
    
    def greet_user(self):
        print(f'Hello {self.first_name} {self.last_name}')
        
my_user = User('kelvin', 'ohanugo', 'male', '07/20/2004')
my_user.describe_user()
my_user.greet_user()
print('\nyou have 5 attempts to enter your login details\n')
my_user.increment_login_attempts()
my_user.increment_login_attempts()
my_user.increment_login_attempts()
my_user.increment_login_attempts()
my_user.increment_login_attempts()
my_user.increment_login_attempts()
my_user.reset_login_attempts()



      

        
 








    
    
     
    
    
   





        
      
   
        
        
