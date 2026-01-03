#1-20 from one
#for num in range(1,21):
 # print(num)

#one_million = list(range(1,1000001))
#print(one_million)
#one_million = [value for value in range(1,1001)]
#print(one_million)

#print(min(one_million))
#print(max(one_million))
#print(sum(one_million))

#odd number
#odd_number = []
#for value in range(3,20,2):
 #   odd_number.append(value)
#print(odd_number)

# multiples of 3
#cube3 = list()
#for value3 in range(1,11):
#    cube3.append(value3**3)
#print(cube3)

#cube from one to ten
#cube = []
#for value in range(1,11):
#    cube.append(value**3)
#print(cube)

#cube = list()
#for value in range(1,11):
 #  cube.append(value**3)
#print(cube)

#for value in range(1,11):
#    print(value)
#cube comprehension
#multiples_of_3 = [value for value in range(3,31,3)]
#print(multiples_of_3)

#age = 12
#if age < 4:
# price = 0
#elif age > 18:
# price = 25
#elif age > 65:
 #price = 40
#else:
 #price = 20
 
# print(f'The price is ${price}')

 #when muliple condtitons is true
 #print('\nMY GOALS\n')
# goals = ['Ai automation', 'Cyber security', 'Animator']
# for goal in goals:
#  print(goal)
#print('\nwhat of trading?\n')
#if 'Trading' not in goals:#type: ignore
# print('It is for investment\n')
#else:
 #print("I don't have any money\n")

#print('what of betting?\n')
#if 'betting' not in goals:#type: ignore
# print("I don't need that now")
#else:
# print("I don't have any money\n")

#print("\n\nSo these are your goals!")


#print("\nConditions for a gaming laptop\n")
#specs = ['intel core i9', '32g RAM', 'OLED screen', 'powerful cooling fan', 'NVIDIA RTX 4090']
#for spec in specs:
# print(spec)
#if 'intel core i9' in specs:
# print('\nThat is part of it!\n')
#if '32g RAM' in specs:
# print('That is part of it!\n')
#if 'duo cooling fan' in specs:
 #print('still part of it\n')

#print('\nThese are my specs for a gaming laptop')

# using if statements with lists
specs = ['intel core i9', '32g RAM', 'OLED screen', 'powerful cooling fan', 'NVIDIA RTX 4090']
#for spec in specs:
 #if spec == '32g RAM':
  #print("\nSorry the 32g RAM is not available at the moment")
 #else:
 # print(f'\n{spec} is required')

#checking whether a list is empty
#specs = []
#if specs:
 #for spec in specs:
  #print(f'\n{spec} is required') 
#else:
# print("\ndo you want a windows 7 laptop")
 


# Using multiple list

specs = ['intel core i9', '32g RAM', 'OLED screen', 'powerful cooling fan', 'NVIDIA RTX 4090']
requested_specs = ['AMD RYZEN 9990', 'powerful cooling fan','64g RAM', "AMOLED screen", "NVIDIA RTX 4090"]
for requested_spec in requested_specs:
 if requested_spec in specs:
   print(f'{requested_spec} is available') 
 else:
  print("This is not available at the moment")



sandwitch_orders = ['tuna sandwitch', 'chicken sandwitch', 'fish sandwitch', 'pizza sandwitch']
finished_sandwitches = []
for sandwitch_order in sandwitch_orders:
        print(f'I made your {sandwitch_order}\n')
        finished_sandwitches.append(sandwitch_order)
for finished_sandwitch in finished_sandwitches:
        print(f'\nThis {finished_sandwitch} was made')
      
    
   





