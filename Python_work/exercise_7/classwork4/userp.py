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
        