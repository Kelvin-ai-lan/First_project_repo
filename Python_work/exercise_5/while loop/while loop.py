# using while loop
num = 1
while num <= 10:
    print(num)
    num += 1

# using for loop
nums = range(1,11)
for num in nums: 
  print(num)

# user input in while loop
user = "Enter your name"
user += "\nOr you can cancel this request by typing 'quit':"
message = ''
while message != 'quit':
    message = input(user)
 
    if message != 'quit':
     print(f'Hello {message}\n')

    
    
# other solution
#while message != 'quit':
#    message = input(user)
#    if message != 'quit':
#      print(f"Hello {message}")
    
