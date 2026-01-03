user_toppings = "\nEnter your desired toppings"
user_toppings += "\nType 'quit' when you are done:"
active = True
while active:
    message = input(user_toppings)
    if message != 'quit':
      print(f"you'll add {message.title()} to their pizza!")
    else:
      active =False  
     
    

