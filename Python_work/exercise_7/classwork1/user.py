class User:
    def __init__(self,first_name, last_name, sex, DOB):
        self.first_name = first_name
        self.last_name = last_name
        self.sex = sex
        self.DOB = DOB
    
    def describe_user(self):
        print(f'your full name is {self.first_name} {self.last_name}')
        print(f'Sex: {self.sex}')
        print(f'Date of birth: {self.DOB}')
    
    def greet_user(self):
        print(f'Hello {self.first_name} {self.last_name}')
        
my_user = User('kelvin', 'ohanugo', 'male', '07/20/2004')
my_user.describe_user()
my_user.greet_user()
