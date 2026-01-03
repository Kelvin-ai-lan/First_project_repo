# This is inherintance

class resturant:
    def __init__(self,resturant_name, cuisine_type, number_serve):
        self.resturant_name = resturant_name
        self.cuisine_type = cuisine_type
        self.number_served = 8
        self.number_serve = number_serve
        
    
    def describe_resturant(self):
        print(f'\nThe name of my resturant is {self.resturant_name}')
        print(f'It is a {self.cuisine_type} resturant')
    
    def open_resturant(self):
        print(f'The resturant is open')
       
    def set_number_served(self):
        self.number_served = self.number_serve

    def read_customer_served(self):
     print(f'The number of customer served is {self.number_served}')
    
 
    def increment_number_served(self,many=7):
        if many < 0:
            print('The number of serves can not be less than 0')
        else:
          self.number_served *= many
        
    def total_customer_served(self):
     print(f'The number of customer served in one week is {self.number_served}')
    
    
myr = resturant('Osano Resturant', 'seafood', 4)
myr.describe_resturant()
myr.open_resturant()
myr.set_number_served()
myr.read_customer_served()
myr.increment_number_served()
myr.total_customer_served()

# Making Extra three resturants
myr1 = resturant('vinchi', 'fastfood', 6)
myr1.describe_resturant()
myr1.open_resturant()
myr1.set_number_served()
myr1.read_customer_served()
myr1.increment_number_served()
myr1.total_customer_served()

myr2 = resturant('suprano', 'African dish', 8)
myr2.describe_resturant()
myr2.open_resturant()
myr2.set_number_served()
myr2.read_customer_served()
myr2.increment_number_served()
myr2.total_customer_served()

myr3 = resturant('plosh', 'European dish', 10)
myr3.describe_resturant()
myr3.open_resturant()
myr3.set_number_served()
myr3.read_customer_served()
myr3.increment_number_served()
myr3.total_customer_served()


class IceCreamStand(resturant):
   def __init__(self, resturant_name, cuisine_type, number_serve):
    super().__init__(resturant_name, cuisine_type, number_serve)
    self.flavors = ['banana', 'strawberry', 'chocolate', 'vanilla']
   
   def des_flavors(self):
      print('\nThese are the ice cream flavors choose your pick!')
      for self.flavor in self.flavors:
         print(f'{self.flavor}\n')

ice = IceCreamStand('Ice kingdom', 'Dessert', 20 )
ice.describe_resturant()
ice.open_resturant()
ice.des_flavors()
ice.set_number_served()
ice.read_customer_served()
ice.increment_number_served()
ice.total_customer_served()






total = myr.number_serve + myr1.number_serve + myr2.number_serve + myr3.number_serve + ice.number_serve
print(f'\nThe total numbers served to all customers is {total}')


Total = myr.number_served + myr1.number_served + myr2.number_served + myr3.number_served + ice.number_served
print(f'The total numbers served to customers in all restuarants in a week specified here is {Total}')


    
         
      



