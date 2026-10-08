from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt


path = Path('data/death_valley_2018_simple.csv')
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
    try:    
        high = int(row[4]) 
        low = int(row[5])
    except ValueError:
        print(f"Missing data for {current_date}")
    else:
        dates.append(current_date)
        highs.append(high)
        lows.append(low)
    
# print(highs)        


plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)


title = ("Daily high and Low temperatures, 2018\nDeath Valley, CA")
ax.set_title(title, fontsize=20)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.savefig("images/High_Low_Graph_Death_Valley.png") 

plt.show()



