class resturant:
    def __init__(self,resturant_name, cuisine_type):
        self.resturant_name = resturant_name
        self.cuisine_type = cuisine_type
    
    def describe_resturant(self):
        print(f'The name of my resturant is {self.resturant_name}')
        print(f'It is a {self.cuisine_type} resturant')
    
    def open_resturant(self):
        print(f'The resturant is open\n')
    
myr = resturant('Osano Resturant', 'seafood')
myr.describe_resturant()
myr.open_resturant()

# Making Extra three resturants
myr1 = resturant('vinchi', 'fastfood')
myr1.describe_resturant()
myr1.open_resturant()

myr2 = resturant('suprano', 'African dish')
myr2.describe_resturant()
myr2.open_resturant()

myr3 = resturant('plosh', 'European dish')
myr3.describe_resturant()
myr3.open_resturant()



