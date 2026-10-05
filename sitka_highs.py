from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt

# path = Path('data/sitka_weather_07-2021_simple.csv')
path = Path('data/sitka_weather_2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)


# Printing the header and their positions 
# for index, column_header in enumerate(header_row):
#     print(index, column_header)


# Extracting and Reading data
dates , highs , lows = [] , [] , []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    high = int(row[4])
    low = int(row[5])
    dates.append(current_date)
    highs.append(high)
    lows.append(low)
    
# print(highs)        


plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)


ax.set_title("Daily high and Low temperatures, 2021", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.savefig("images/High_Low_Graph_Sitka.png") 

plt.show()

