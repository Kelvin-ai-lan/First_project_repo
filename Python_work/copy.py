from plotly.graph_objs import Bar, Layout
from plotly import offline

from dice import Rolldice

die = Rolldice()

# Make some rolls, and store results in a list.
results = []

for i in range(100):
    result = die.roll()
    results.append(result)

# Analyze the results.
frequencies = []

for value in range(1, die.num_points + 1):
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
x_values = list(range(1, die.num_points + 1))

data = [Bar(x= x_values, y= frequencies)]

x_axis_config = {'title' : 'Result'}
y_axis_config = {'title' : 'Frequency of result'}

layout = Layout(title= 'Results of rolling one D6 100 times', xaxis= x_axis_config, yaxis= y_axis_config)
offline.plot({'data': data, 'layout': layout}, filename= 'd6.html')

