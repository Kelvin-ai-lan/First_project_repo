#users = ['kevin', 'admin', 'palmer', 'sancho', 'gusto']
#for user in users:
    #if user == 'admin':
   #  print("Welcome admin, would you like to view status report?")
  #  else:
 #      print(f'welcome {user}, how are you doing, thank you for logging in again :)')

#users = []
#if users:
 #for user in users:
    #if user == 'admin':
    # print("Welcome admin, would you like to view status report?")
   # else:
  #     print(f'welcome {user}, how are you doing, thank you for logging in again :)')
#else:
 # print("We need to find some users!")


# checking usernames


current_users = ['klop', 'eggsause', 'loum', 'Milo', 'JUMBO']
new_users = ['pop', 'KLOP', 'LOUM', 'pep', 'smp']

# List comprehension
#current_users_lower = [user.lower() for user in current_users]
#for new_user in new_users:
 # if new_user.lower() in current_users_lower:
  #  print(f"Sorry this username {new_user} is already used, please use a new one")
  #else:
   # print(f'Welcome {new_user}')



# another method
current_users_lower = []
for user in current_users:
  lower = user.lower()
  current_users_lower.append(lower)#type: ignore
for new_user in new_users:
  if new_user.lower() in current_users_lower:
    print(f"Sorry this username {new_user} is already used, please use a new one")
  else:
    print(f'Welcome {new_user}')
