from employee import Employee

def test_default_raise():
    msg = Employee(fname='kelvin', lname='ohanugo',annualsalary= 5000)
    msg.give_raise(0)
    assert msg.fname == 'Kelvin'
    assert msg.lname == 'Ohanugo'
    assert msg.annualsalary == 5000

def test_custom_raise():
    msg = Employee(fname='kelvin', lname='ohanugo',annualsalary= 100000)
    assert msg.fname == 'Kelvin'
    assert msg.lname == 'Ohanugo'
    assert msg.annualsalary == 100000
    


