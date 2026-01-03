from survey import NoiseMakers as NM

def test_list_of_noise_makers():
    msg = NM(names='kelvin')
    msg.store_names_of_noise_makers()
    assert 'Kelvin', '' in  msg.noisemakers


def test_three_list_of_noise_makers():
    msg = NM(names= ['kelvin', 'kerry', 'machalla', 'lota'])
    for name in msg.names:
        msg.store_names_of_noise_makers(name)
    
    for name in msg.names:
        assert name in msg.noisemakers
    