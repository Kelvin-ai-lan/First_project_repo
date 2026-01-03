import cities_name as cn

def test_city_country():
    msg = cn.city_name_and_country(country_name='Nigeria', country_city='Lagos')
    assert msg == 'Nigeria, Lagos'

def test_city_country_and_population():
    msg = cn.city_name_and_country(country_name='Nigeria', country_city='Lagos', population='200000000')
    assert msg == 'Nigeria, Lagos, 200000000'
