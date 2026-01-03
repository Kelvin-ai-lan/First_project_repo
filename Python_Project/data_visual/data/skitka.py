import csv
from datetime import datetime
import matplotlib.pyplot as plt

filename = ('/Users/kelvin/myrepo/Python Project/data_visual/data/san_francisco_2018.csv')

with open(filename) as f:
    read = csv.reader(f)
    header_row = next(read)
 
    # for index, column_value in enumerate(header_row):
    #     print(index, column_value)
    current_dates, highs, lows = [], [], []
    for row in read:
        current_date = datetime.strptime(row[2], '%m/%d/%Y')
        try:
           high = int(row[5]) # The row start from zero
           low = int(row[6])
        except ValueError:
            print(f"The Data does not exist in {current_date}")
        highs.append(high) # type:ignore
        current_dates.append(current_date)
        lows.append(low) # type:ignore
    

# Plot the high temperatures.
plt.style.use('ggplot')
fig, ax = plt.subplots()
ax.plot(current_dates,highs, c= 'red', alpha = 0.5)
ax.plot(current_dates, lows, c='blue', alpha = 0.5)
plt.fill_between(current_dates, highs, lows, facecolor = 'green', alpha = 0.5)
#format plot
fig.autofmt_xdate()
ax.set_title("Daily high temperatures and low temperatures - 2018\nSan-Francisco", fontsize= 24)
ax.set_xlabel(" ", fontsize= 16)
ax.set_ylabel("Temperature(F)", fontsize= 16)
ax.set_ylim(20,120)
ax.tick_params(axis= 'both', which = 'major', labelsize= 16)

plt.show()

