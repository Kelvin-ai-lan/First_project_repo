# from pathlib import Path as num
# m = num('num.txt')

# print('......ENTER ANY TWO NUMBER AND IT WILL BE ADDED........\n')

# while True:

#  try:
#     msg = int(input("Enter your first number: "))
#     msn = int(input("Enter your second number: "))
#     sum = msg + msn
#     q = input("Type 'c' to continue and 'q' to quit: ")
    
#     if q.lower() == 'c':
#         n = m.write_text(str(sum))
#         print(n)
#         continue
    
#     elif q.lower() == 'q':
#         n = m.write_text(str(sum))
#         print(n)
#         print('\n....Your data has been recorded.....')
#         break
#  except ValueError:
#     print('\nType an integer not a number\n')
 
# This code overwrite the data

from pathlib import Path as num
m = num('num.txt')

print('......ENTER ANY TWO NUMBER AND IT WILL BE ADDED........\n')

while True:

 try:
    msg = int(input("Enter your first number: "))
    msn = int(input("Enter your second number: "))
    sum = msg + msn
    q = input("Type 'c' to continue and 'q' to quit: ")
    
    if q.lower() == 'c':
        with open(m, 'a') as file:
           n = file.write(f'{sum}\n')
           print(n)
        continue
    
    elif q.lower() == 'q':
         with open(m, 'a') as file:
           n = file.write(f'{sum}\n')
           print(n)
           print('\n....Your data has been recorded.....')
         break
 except ValueError:
     print('\nType a number not a text or letter\n')

    
# This code store the data
