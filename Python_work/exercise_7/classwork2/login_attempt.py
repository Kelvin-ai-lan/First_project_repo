class User:
    def __init__(self,first_name, last_name, sex, DOB):
        self.first_name = first_name
        self.last_name = last_name
        self.sex = sex
        self.DOB = DOB
        self.login_attempts = 5
    
     
    
    def describe_user(self):
        print(f'your full name is {self.first_name} {self.last_name}')
        print(f'Sex: {self.sex}')
        print(f'Date of birth: {self.DOB}')

    def decrement_login_attempts(self):
        if self.login_attempts > 0:
         self.login_attempts -= 1
         print(f'you have {self.login_attempts} remaining')
        else:
            print('No login attempts left!')

    
    

    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f'\nThe number of login attempts is {self.login_attempts}')
        print('Please wait for 25 seconds')
    
    def greet_user(self):
        print(f'Hello {self.first_name} {self.last_name}')
        
my_user = User('kelvin', 'ohanugo', 'male', '07/20/2004')
my_user.describe_user()
my_user.greet_user()
print('\nyou have 5 attempts to enter your login details\n')
my_user.decrement_login_attempts()
my_user.decrement_login_attempts()
my_user.decrement_login_attempts()
my_user.decrement_login_attempts()
my_user.decrement_login_attempts()
my_user.decrement_login_attempts()
my_user.reset_login_attempts()



