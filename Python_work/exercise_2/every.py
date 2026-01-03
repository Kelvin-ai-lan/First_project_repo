#using list
list_of_mountains = ["everest", "takar", "koros", "jumanji"]
list_of_Languages = ["igbo", "yoruba", "chinese", "english" ]
list_of_countries = ["united states", "mexico", "ghana", "england"]
list_of_names = ["kelvin","kerry","henry","angel"]
print("\n\t\t\t\t\t\t\tEXAMPLE OF NOUN IN A LIST\n")
print("\nMountains:")
print(list_of_mountains)
print("\nLanguages:")
print(list_of_Languages)
print("\nCountries:")
print(list_of_countries)
print("\nNames:")
print(list_of_names)
#using sorted function to arrange the elements in Alphabetical order
print("\nMountains in alphabetically order:")
print(sorted(list_of_mountains))
print("\nLanguages in alphabetically order:")
print(sorted(list_of_Languages))
print("\nCountries in alphabetically order:")
print(sorted(list_of_countries))
print("\nNames in alphabetically order:")
print(sorted(list_of_names))
#using sorted function and reverse=True function to arrange the elements in Reverse-Alphabetical order
print("\nMountains in Reverse-alphabetical order:")
print(sorted(list_of_mountains,reverse=True))
print("\nLanguages in Reverse-alphabetical order:")
print(sorted(list_of_Languages,reverse=True))
print("\nCountries in Reverse-alphabetical order:")
print(sorted(list_of_countries,reverse=True))
print("\nNames in Reverse-alphabetical order:")
print(sorted(list_of_names,reverse=True)) 
#using reverse function to list the elements from the last
print("\nMountains in Reverse order:")
list_of_mountains.reverse()
print(list_of_mountains)
print("\nLanguages in Reverse order:")
list_of_Languages.reverse()
print(list_of_Languages)
print("\nCountriess in Reverse order:")
list_of_countries.reverse()
print(list_of_countries)
print("\nNames in Reverse order:")
list_of_names.reverse()
print(list_of_names)
#Reversing back to the original list using reverse function again
list_of_mountains.reverse()
list_of_Languages.reverse()
list_of_countries.reverse()
list_of_names.reverse()
#printing the original list again
print("\nOriginal list of Mountains:")
print(list_of_mountains)
print("\nOriginal list of Languages:")
print(list_of_Languages)
print("\nOriginal list of Countries:")
print(list_of_countries)
print("\nOriginal list of Names:")
print(list_of_names)
#using sort function to list the elements in alaphabetical order however it can not retain the original list
print("\nMountains in alphabetically order again:")
list_of_mountains.sort()
print(list_of_mountains)
print("\nLanguages in alphabetically order again:")
list_of_Languages.sort()
print(list_of_Languages)
print("\nCountries in alphabetically order again:")
list_of_countries.sort()
print(list_of_countries)
print("\nnames in alphabetically order again:")
list_of_names.sort()
print(list_of_names)
print("\nMountains in Reverse-alphabetical order again:")
list_of_mountains.sort(reverse=True)
print(list_of_mountains)
print("\nLanguages in Reverse-alphabetical order again:")
list_of_Languages.sort(reverse=True)
print(list_of_Languages)
print("\nCountries in Reverse-alphabetical order again:")
list_of_countries.sort(reverse=True)
print(list_of_countries)
print("\nNames in Reverse-alphabetical order again:")
list_of_names.sort(reverse=True)
print(list_of_names)
#Assigning a new variable to use len function the get each number of list and the total
print("\nNumbers of Mountains:")
number_of_mountains = len(list_of_mountains)
print(f'The number of mountains is {number_of_mountains}')
print("\nNumbers of Languages:")
number_of_languages = len(list_of_Languages)
print(f'The number of languages is {number_of_languages}')
print("\nNumbers of Countries:")
number_of_countries = len(list_of_countries)
print(f'The number of countries is {number_of_countries}')
print("\nNumbers of Names:")
number_of_names = len(list_of_names)
print(f'The number of names is {number_of_names}')
total_numbers = number_of_mountains + number_of_languages + number_of_countries + number_of_names
print(f'\nThe total number of everything is {total_numbers}')
print("\nWow 100 lines!!")
#Deleting all the list
print("\nDeleting all the list......")
del list_of_mountains[3]
del list_of_mountains[2]
del list_of_mountains[1]
del list_of_mountains[0]
print(list_of_mountains)
del list_of_Languages[3]
del list_of_Languages[2]
del list_of_Languages[1]
del list_of_Languages[0]
print(list_of_Languages)
del list_of_countries[3]
del list_of_countries[2]
del list_of_countries[1]
del list_of_countries[0]
print(list_of_countries)
del list_of_names[3]
del list_of_names[2]
del list_of_names[1]
del list_of_names[0]
print(list_of_names)






