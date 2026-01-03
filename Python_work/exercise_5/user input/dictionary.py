responses = {}
active = True  # Giving the boolean true to the variable active
while active:  # as far the condition is true
     name = input("\nWhat is your name:")
     response = input("\nAre you a football fan? (Yes/No) ")
     response = response.lower() # convert whatever the user enter to lower case
     name = name.title() # convert whatever the user enter to title
     if response == 'yes':
       response1 = input("\nWhat is your favourite club:")
       response1 = response1.title()
       responses[name] = response1 # adding whatever the user typed to the dictionary with his input name as the key and the favourite club as the value
       response2 = input("\nYou can type 'quit' to close the program or type 'continue' to continue the program:")
       response2 = response2.lower()
       if response2 == 'quit':
        print("\nName\tFavorite football club")
        for names, clubs in responses.items(): # using for loop to loop through out the dictionary
            print(f'{names} : {clubs}')
            active = False   # the boolean here is false because the user typed quit and the program ends here
       elif response2 == 'continue':
         print("\nName\tFavorite football club")
         for names, clubs in responses.items():
             print(f'{names} : {clubs}')
             active = True  # the boolean here is true because the user typed continue and the program continues
       else:
           print('logical error')
           break # if the user doesn't type either quit or continue the programs says logical error and the programs ends
      
     elif response == 'no': # if the user says no of whether he is a football fan
        responses[name] = 'none'  # adding whatever the user typed to the dictionary with his input name as the key but in this case the value is none
        response2 = input("\nYou can type 'quit' to close the program or type 'continue' to continue the program:")
        response2 = response2.lower()
        if response2 == 'quit':
         print("\nName\tFavorite football club")
         for names, clubs in responses.items():
            print(f'{names} : {clubs}')
            break
        elif response2 == 'continue':
         print("\nName\tFavorite football club")
         for names, clubs in responses.items():
             print(f'{names} : {clubs}')
             active = True
        else:
          print('logical error')
          break
     else:
        print('logical error')
        break  # if the user doesn't type either yes or no when the program ask whether the user is a football fan it shows logical error then the program ends
        
              
        
