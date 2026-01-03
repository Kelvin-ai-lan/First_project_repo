class Employee:
    def __init__(self, fname: str, lname: str, annualsalary: int=0):
        self.fname = fname.title()
        self.lname = lname.title()
        self.annualsalary = annualsalary

    def give_raise(self, r: int):
        k = f'${self.annualsalary + 5000 + r}'
        print(k)
    
# msg = Employee('kelvin', 'ohanugo')
# msg.give_raise(100)