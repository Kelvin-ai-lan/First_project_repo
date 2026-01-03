
# storing dictionaries in a list
#kerry = {'age': 21, 'gender': 'male', 'discipline': 'Computer science'}
#kelvin = {'age': 21, 'gender': 'male', 'discipline': 'physics'}
#henry = {'age': 22, 'gender': 'male', 'discipline': 'Computer science'}

#siblings = []
#for sibling in range(30):
 #   sibling = {'age': 22, 'gender': 'male', 'discipline': 'Computer science'}
  #  siblings.append(sibling)#type: ignore
    

#for siblinger in siblings[:5]:
 #   print(siblinger)
#print('...')

#print(f'\nTotal number of siblings is {len(siblings)}\n') 


# using list comprehension

#siblings = [ {'age': 22, 'gender': 'male', 'discipline': 'Computer science'} for _ in range(30)] # _ is not a variable.

#for siblinger in siblings[:5]:
#    print(siblinger)
#print('...')

#print(f'\nTotal number of siblings is {len(siblings)}') 


 # modifying by using if statement
siblings = []
for sibling in range(30):
    sibling = {'age': 22, 'gender': 'male', 'discipline': 'Computer science'}
    siblings.append(sibling)#type: ignore
    
for sibling1 in siblings[0:3]:
    if sibling1['age'] == 22:
        sibling1['age'] = 24
        sibling1['gender'] = 'female'
        sibling1['discipline'] = 'computer engineering'
    elif sibling1['age'] == 24:
        sibling1['age'] = 25
        sibling1['gender'] = 'trans'
        sibling1['discipline'] = 'pornstar'






for siblinger in siblings[:5]:
   print(siblinger)

print('...')    

