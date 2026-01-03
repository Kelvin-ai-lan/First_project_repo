#print('These are my GPA records:')
GPA100 = '3.5'
GPA200 = '3.0'
GPA300 = '5.0'
GPA400 = '3.4'

myGpa = [GPA100,GPA200,GPA300,GPA400]
levels = ['100 level', '200 level', '300 level', '400 level']
myrecords = {'level': levels,'GPA': myGpa,}
for level, gpa in zip(myrecords['level'], myrecords['GPA']): # zip() function combines two or more sequences ( lik lists or tuples together element. It creates pairs (or tuples) from the items in the input sequences.
  print(f'{level} : {gpa}')



# excercise 
#pizza = {
 #'crust': 'thick',
 #'toppings': ['mushrooms', 'extra cheese'],
 #}
# Summarize the order.
#print(f"You ordered a {pizza['crust']}-crust pizza with the following toppings:")


#for topping in pizza['toppings']:
 # print(f"\t{topping}")


#fav_social_media = {'jane': ['tiktok', 'instagram'], 'john': ['facebook'], 'henry': ['snapshat','whatsapp']}
#for name,social_medias in fav_social_media.items():
        #if len(social_medias) > 1:
         #print(f"\n{name.title()}'s favourite social media are:\n")
         #for social_media in social_medias:
         #   print(f'- {social_media}')
        #else:
        # print(f"\n{name}'s favouite social media is {social_medias[0]}")
        
          

      
    
    #else:
     # print(f"\n{name}'s favouite social media is {social_media}")

      
       
    
     
    
    
    
    
    #print(f"\n{name.title()}'s favourite social media are:\n")
    #for social_media in social_medias:
     # print(social_media)


    

    

