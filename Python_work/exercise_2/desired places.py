print("\t\t\tNAME OF PLACES I WANT TO GO\n\n")
desired_places = ["london", "germany", "new york City", "paris", "eygpt", "manchester"]
print(desired_places)
print("\nIn Alphabetical Order:\n")
print(sorted(desired_places))
#It only works in lower case 
print("\nIn Reverse-Alpabetical Order:\n")
#I used sorted function and reverse=True to list the index values in reverse order alphabetically
print(sorted(desired_places,reverse=True))
#I used the reverse function for the original list
print("\nIn Reverse Order:\n")
desired_places.reverse()
print(desired_places)
print("\nBack to the original list:\n")
desired_places.reverse()
print(desired_places)
print("\nIn Alphabetical Order again:\n")
desired_places.sort()
print(desired_places)
print("\nIn Reverse-Alphabetical Order again:\n")
desired_places.sort(reverse=True)
print(desired_places)
