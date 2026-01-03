name1 = {'first name': 'goat',
         'last name': 'john',
         'age': 19,
         'location': 'pesinvenia',
         }
name2 = {'first name': 'henry',
         'last name': 'hart',
         'age': 19,
         'location': 'sweville',
         }
name3 = {'first name': 'john',
         'last name': 'connor',
         'age': 20,
         'location': 'judgement',
         }

people = [name1, name2, name3]

#for names1,names2,names3 in zip(people[0].keys(),people[1].keys(),people[2].keys()):
   #if names1 in name1:
    #print(f'{names1} : {name1[names1]}')
   #if names2 in people[1]:
    #print(f'{names2} : {name2[names2]}')
         


   # print(f'{names1} : {name1[names1]}')
    #print(f'{names2} : {name2[names2]}')
    #print(f'{names3} : {name3[names3]}')
for names1 in name1.keys():
    print(f'{names1} : {name1[names1]}\n')
for names2 in name2.keys():
    print(f'{names2} : {name2[names2]}\n')
for names3 in name3.keys():
    print(f'{names3} : {name3[names3]}\n')
