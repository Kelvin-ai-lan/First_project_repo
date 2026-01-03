import pytest
from survey import NoiseMakers as NM

@pytest.fixture
def noise_makers():
    noise_makers = NM(names='')
    return noise_makers

def test_single_noise_makers(noise_makers):
    noise_makers.store_names_of_noise_makers()
    assert 'Kelvin' in  noise_makers.noisemakers
    
