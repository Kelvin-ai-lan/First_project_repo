from plotly.graph_objs import Bar, Layout
from plotly import offline

from dice import Rolldice

die_1 = Rolldice()
die_2 = Rolldice()
die_3 = Rolldice()

# Make some rolls, and store results in a list.
results = []

for i in range(1000):
    result = die_1.roll() + die_2.roll() + die_3.roll()
    results.append(result)

# Analyze the results.
frequencies = []
max_points = die_1.num_points + die_2.num_points + die_3.num_points

for value in range(3, max_points + 1):
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
x_values = list(range(3, max_points + 1))

data = [Bar(x= x_values, y= frequencies)]

x_axis_config = {'title' : 'Result', 'dtick' : 1}
y_axis_config = {'title' : 'Frequency of result'}

layout = Layout(title= 'Results of rolling Three D6 1000 times', xaxis= x_axis_config, yaxis= y_axis_config)
offline.plot({'data': data, 'layout': layout}, filename= '3_d6.html')


