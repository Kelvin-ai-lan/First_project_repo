# using flag
user = "Enter your name"
user += "\nOr you can cancel this request by typing 'quit':"
function = True # Flag is a varaiable use to determine the overall conditions whether it is true or false 
while function:
    message = input(user)
    if message == 'quit':
     function = False
    else:
       print(f"hello {message}\n")



