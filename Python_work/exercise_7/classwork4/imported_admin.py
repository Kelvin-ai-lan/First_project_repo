class User:
    def __init__(self,first_name, last_name, sex, DOB):
        self.first_name = first_name
        self.last_name = last_name
        self.sex = sex
        self.DOB = DOB
    
    def describe_user(self):
        print(f'Name: {self.first_name}')
        print(f'Surname: {self.last_name}')
        print(f'Sex: {self.sex}')
        print(f'Date of birth: {self.DOB}')
    
    def greet_user(self):
        print(f'\nHello {self.first_name} {self.last_name}')
        
#my_user = User('kelvin', 'ohanugo', 'male', '07/20/2004')
#my_user.describe_user()
#my_user.greet_user()



class Priviledges:
    def __init__(self):
        self.priviledges = ['can add post', 'can delete post', 'can ban user', 'can recreate rules']
    
    def show_priviledges(self):
        print(f'These are the list of priviledges that the admin can do in a group')
        for self.priv in self.priviledges:
            print(self.priv)
        
    
    


class Admin(User):
    def __init__(self):
        self.priviledge = Priviledges()
   
#msg = Admin()
#msg.priviledge.show_priviledges()







    
    
    
        

