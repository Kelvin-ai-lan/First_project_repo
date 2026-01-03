class resturant:
    def __init__(self,resturant_name, cuisine_type):
        self.resturant_name = resturant_name
        self.cuisine_type = cuisine_type
        self.number_served = 8
    
    def describe_resturant(self):
        print(f'\nThe name of my resturant is {self.resturant_name}')
        print(f'It is a {self.cuisine_type} resturant')
    
    def open_resturant(self):
        print(f'The resturant is open')

            
    def set_number_served(self, number_serve):
        self.number_served = number_serve

    def read_customer_served(self):
     print(f'The number of customer served is {self.number_served}')
    
      
    def increment_number_served(self,many=7):
        if many < 0:
            print('The number of serves can not be less than 0')
        else:
          self.number_served *= many
        

    def total_customer_served(self):
     print(f'The number of customer served in one week is {self.number_served}')
    


    
      
    
myr = resturant('Osano Resturant', 'seafood')
myr.describe_resturant()
myr.open_resturant()
myr.set_number_served(4)
myr.read_customer_served()
myr.increment_number_served()
myr.total_customer_served()

# Making Extra three resturants
myr1 = resturant('vinchi', 'fastfood')
myr1.describe_resturant()
myr1.open_resturant()
myr1.set_number_served(6)
myr1.read_customer_served()
myr1.increment_number_served()
myr1.total_customer_served()

myr2 = resturant('suprano', 'African dish')
myr2.describe_resturant()
myr2.open_resturant()
myr2.set_number_served(8)
myr2.read_customer_served()
myr2.increment_number_served()
myr2.total_customer_served()

myr3 = resturant('plosh', 'European dish')
myr3.describe_resturant()
myr3.open_resturant()
myr3.set_number_served(10)
myr3.read_customer_served()
myr3.increment_number_served()
myr3.total_customer_served()

Restuarnt = resturant('plosh', 'European dish')
print(f'\nThe number of customer served is {Restuarnt.number_served}')



