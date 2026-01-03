import pytest
from employee import Employee

@pytest.fixture

def employee_raise():
    msg = Employee(fname='kelvin', lname='ohanugo',annualsalary=0)
    return msg

def test_default_raise(msg):
    assert msg.fname == 'Kelvin'
    assert msg.lname == 'Ohanugo'
    assert msg.annualsalary == 5000

def test_custom_raise(msg):
    msg = Employee(fname='kelvin', lname='ohanugo',annualsalary= 100000)
    assert msg.fname == 'Kelvin'
    assert msg.lname == 'Ohanugo'
    assert msg.annualsalary == 100000