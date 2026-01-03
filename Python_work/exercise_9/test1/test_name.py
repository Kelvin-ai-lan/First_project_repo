import fname as f

def test_full_name():
    msg = f.fname(firstn= 'Kelvin', lastn='ohanugo')
    assert msg == 'Kelvin Ohanugo'



def test_fullname_with_middle_name():
    msg = f.fname(firstn= 'kelvin', midname= 'Elochukwu' ,lastn= 'ohanugo')
    assert msg == 'Kelvin Ohanugo Elochukwu'
    