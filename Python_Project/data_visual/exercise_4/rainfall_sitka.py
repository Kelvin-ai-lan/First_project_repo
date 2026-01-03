import csv
from datetime import datetime
import matplotlib.pyplot as plt

filename = ('/Users/kelvin/myrepo/Python Project/data_visual/data/death_valley_2018_simple.csv')

with open(filename) as f:
    read = csv.reader(f)
    header_row = next(read)
 
    # for index, column_value in enumerate(header_row):
    #     print(index, column_value)
    current_dates, rains = [], []
    for row in read:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        try:
           #high = int(row[4]) # The row start from zero
           #low = int(row[5])
            rain = float(row[3])
             
        except ValueError:
            print(f"The Data does not exist in {current_date}")
        # highs.append(high) # type:ignore
        else:
           current_dates.append(current_date)
        # lows.append(low) # type:ignore
           rains.append(rain)# type:ignore
    


# Plot the high temperatures.
plt.style.use('ggplot')
fig, ax = plt.subplots()
# ax.plot(current_dates, c= 'red', alpha = 0.5)
ax.plot(current_dates, rains, c='blue', alpha = 0.5)
# plt.fill_between(current_dates, rains, facecolor = 'green', alpha = 0.5)
#format plot
fig.autofmt_xdate()
ax.set_title("Daily Rainfall amounts - 2018\n death valley, CA", fontsize= 24)
ax.set_xlabel(" ", fontsize= 16)
ax.set_ylabel("Rainfall", fontsize= 16)
ax.tick_params(axis= 'both', which = 'major', labelsize= 16)

plt.show()

