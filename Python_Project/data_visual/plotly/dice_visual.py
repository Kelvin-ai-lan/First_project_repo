from plotly.graph_objs import Bar, Layout
from plotly import offline

from dice import Rolldice

die_1 = Rolldice()
die_2 = Rolldice(10)

# Make some rolls, and store results in a list.
results = []

for i in range(50_000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

# Analyze the results.
frequencies = []
max_points = die_1.num_points + die_2.num_points

for value in range(2, max_points + 1):
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
x_values = list(range(2, max_points + 1))

data = [Bar(x= x_values, y= frequencies)]

x_axis_config = {'title' : 'Result', 'dtick' : 1}
y_axis_config = {'title' : 'Frequency of result'}

layout = Layout(title= 'Results of rolling D6 and a D10,  50,000 times', xaxis= x_axis_config, yaxis= y_axis_config)
offline.plot({'data': data, 'layout': layout}, filename= 'd6_d10.html')

