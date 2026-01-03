#user_toppings = "\nEnter your desired toppings"
#user_toppings += "\nType 'quit' when you are done:"
#while True:
    #message = input(user_toppings)
    #if message == 'quit':
    #    break
    #else:
     # print(f"you'll add {message.title()} to their pizza!")

# chatgpt
#active = True
#while True:
 #   age = input("Please enter your age\nOr you can choose to cancel by typing 'quit':")
  #  if age.lower() == 'quit':
   #   active = False
    #if age.isdigit(): # isdigit() ensures only numeric input is processed
    #    num_age = int(age)
     #   if num_age < 3:
      #   print("Your ticket is free")
       #  active = False
        #elif num_age >= 3 and num_age <= 12:
         #print("Your ticket cost $10")
         #active = False
        #elif num_age > 12:
         #print("Your ticket cost $15")
         #active = False
        #else:
         # print("Invalid input enter, Please enter a number or type 'quit'.")

        

#while True:
   # age = input("Please enter your age\nOr you can choose to cancel by typing 'quit':")
    #if age.lower() == 'quit':
     # break
    #try:
     #   num_age = int(age)
      #  if num_age < 3:
       #  print("Your ticket is free")
        # break
        #elif num_age >= 3 and num_age <= 12:
         #print("Your ticket cost $10")
         #break
        #else:
         #print("Your ticket cost $15")
         #break
    #except ValueError:
          #print("Invalid input enter, Please enter a number or type 'quit'.")
         # break

# using conditions
#user_toppings = "\nEnter your desired toppings"
#user_toppings += "\nType 'quit' when you are done:"
#message = ''
#while message != 'quit':
 #   message = input(user_toppings)
  #  if message != 'quit':
   #     print(f'Adding {message} to the pizza!')

# using an active variable

#user_toppings = "\nEnter your desired toppings"
#user_toppings += "\nType 'quit' when you are done:"
#active = True
#while active:
 #   message = input(user_toppings)
  #  if message != 'quit':
   #     print(f'Adding {message} to the pizza!')
    #else:
     #   active = False
 # another solution   
#user_toppings = "\nEnter your desired toppings"
#user_toppings += "\nType 'quit' when you are done:"
#active = True
#while active:
 #   message = input(user_toppings)
  #  if message == 'quit':
   #     active = False
    #else:
     #   print(f'Adding {message} to the pizza!')

# using break statement
#user_toppings = "\nEnter your desired toppings"
#user_toppings += "\nType 'quit' when you are done:"
#while True:
 #   message = input(user_toppings)
  #  if message == 'quit':
   ##     break
    #else:
     #    print(f'Adding {message} to the pizza!')

# infinity loop

infinty = "Whatever you enter it will be repeated until you cancel it"
infinty += "\nWell except a number:"
message = input(infinty)
while True:
 
    if message:
     print(message)
    if message.isdigit():
            print("I thought i told you not to print anything except a number :(\n")
            break
    



    


