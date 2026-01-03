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
        print(f'\nHello {self.first_name} {self.last_name}')
        
my_user = User('kelvin', 'ohanugo', 'male', '07/20/2004')
my_user.describe_user()
my_user.greet_user()


class user_gamail(User):
    def __init__(self, first_name, last_name, sex, DOB):
        super().__init__(first_name, last_name, sex, DOB)
        self.password = 1234
        self.primary_phone_number = 9115350734
        
    def your_gmail_account(self):
        print('\nYOUR GMAIL ACCOUNT')
        user = {'first name': self.first_name,
                'last name': self.last_name,
                'sex': self.sex,
                'Date of birth': self.DOB
               }
        for log, logo in user.items():
         print(f'{log} : {logo}')

        
        #login.append(user)
       

    def describe_gmail_account(self):
        print(f'Your email address is {self.first_name} {self.last_name} @gamil.com')
        print(f'you password is {self.password}')
        print(f'you phone number is {self.primary_phone_number}')
    
    def greet_user(self):
        print(f'Hello {self.first_name} {self.last_name}, your email address is {self.first_name} {self.last_name} @gamil.com')
        
    
#login = []
my_login_user = user_gamail('kelvin', 'ohanugo', 'male', '20/07/2004')
my_login_user.greet_user()
my_login_user.your_gmail_account()
my_login_user.describe_gmail_account()


        
