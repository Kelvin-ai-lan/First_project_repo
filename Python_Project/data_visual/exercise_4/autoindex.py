import pandas as pd
import matplotlib.pyplot as plt

filename = ('/Users/kelvin/myrepo/Python Project/data_visual/data/sitka_weather_2018_simple.csv')

# Copy from Meta Ai

def plot_temperature(data, station_name):
    # Get the header row to determine column indexes
    headers = data.columns
   
    # Find the indexes of 'TMIN' and 'TMAX' columns
    tmin_index = headers.get_loc('TMIN')
    tmax_index = headers.get_loc('TMAX')
    
    # Extract the relevant data
    tmin_data = data.iloc[:, tmin_index]
    tmax_data = data.iloc[:, tmax_index]
    
    # Plot the data
    plt.style.use('ggplot')
    plt.plot(tmin_data, label= 'TMIN')
    plt.plot(tmax_data, label= 'TMAX')
   
    # Generate an appropriate title using the station name
    plt.title(f'Temperature (TMIN & TMAX) for {station_name}' )
    plt.xlabel('Date')
    plt.ylabel('Temperature')
    plt.legend()
    plt.show()
   

data = pd.read_csv(filename)
plot_temperature(data, 'Sitka')