class NoiseMakers:
    def __init__(self, names):
        self.names = names
        self.noisemakers = []  
    
    def store_names_of_noise_makers(self, n='' ):
        self.noisemakers.append(self.names)
        self.noisemakers.append(n)
     
        


    def show_names_of_noise_makers(self):
        print('These are the list of stubborn noise makers: \n')
        for i, noisemake in enumerate(self.noisemakers):
           print(f'{i+1}. {noisemake}')

