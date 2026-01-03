def make_shirt(size:str , text_on_shirt: str):
    """My favourite shirt"""
    print(f"The size of my T-shirt is {size} and the message is '{text_on_shirt}'")
make_shirt('large', 'I love jesus') # postional argument
make_shirt(text_on_shirt= 'I love jesus', size= 'large') # keyword argument