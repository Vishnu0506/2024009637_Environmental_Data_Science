import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import pooch

POOCH = pooch.create(
    path=pooch.os_cache("noaa-data"),
    base_url="doi:10.5281/zenodo.5553029/",
    registry={
        "HEADERS.txt": "md5:2a306ca225fe3ccb72a98953ded2f536",
        "CRND0103-2016-NY_Millbrook_3_W.txt": "md5:eb69811d14d0573ffa69f70dd9c768d9",
        "CRND0103-2017-NY_Millbrook_3_W.txt": "md5:b911da727ba1bdf26a34a775f25d1088",
        "CRND0103-2018-NY_Millbrook_3_W.txt": "md5:5b61bc687261596eba83801d7080dc56",
    },
)

with open(POOCH.fetch("HEADERS.txt")) as fp:
    data = fp.read()

lines = data.split('\n')
headers = lines[1].split()

dframes = []

for year in range(2016, 2019):
    fname = f"CRND0103-{year}-NY_Millbrook_3_W.txt"

    df_year = pd.read_csv(
        POOCH.fetch(fname),
        parse_dates=[1],
        names=headers,
        header=None,
        sep=r'\s+',
        na_values=[-9999.0, -99.0]
    )

    dframes.append(df_year)

df = pd.concat(dframes)
df = df.set_index('LST_DATE')

t_daily_min = df.T_DAILY_MIN.values
t_daily_max = df.T_DAILY_MAX.values
t_daily_mean = df.T_DAILY_MEAN.values
p_daily_calc = df.P_DAILY_CALC.values

soil_moisture_5 = df.SOIL_MOISTURE_5_DAILY.values
soil_moisture_10 = df.SOIL_MOISTURE_10_DAILY.values
soil_moisture_20 = df.SOIL_MOISTURE_20_DAILY.values
soil_moisture_50 = df.SOIL_MOISTURE_50_DAILY.values
soil_moisture_100 = df.SOIL_MOISTURE_100_DAILY.values

date = df.index.values

print("Weather data loaded successfully!")
print("Total observations:", len(date))

dates = date.astype('datetime64[D]')

fig, (ax1, ax2, ax3) = plt.subplots(
    3, 1,
    figsize=(12, 9),
    sharex=True
)

ax1.fill_between(
    dates,
    t_daily_min,
    t_daily_max,
    color='lightgray',
    label='Daily temperature range'
)

ax1.plot(
    dates,
    t_daily_mean,
    color='magenta',
    linewidth=1,
    label='Daily mean temperature'
)

ax1.set_ylabel('Temperature (°C)')
ax1.legend(loc='upper right')
ax1.grid(True, alpha=0.3)

ax2.plot(
    dates,
    p_daily_calc,
    color='blue',
    linewidth=0.8
)

ax2.set_ylabel('Precipitation (mm/day)')
ax2.grid(True, alpha=0.3)

ax3.plot(dates, soil_moisture_5, label='5 cm')
ax3.plot(dates, soil_moisture_10, label='10 cm')
ax3.plot(dates, soil_moisture_20, label='20 cm')
ax3.plot(dates, soil_moisture_50, label='50 cm')
ax3.plot(dates, soil_moisture_100, label='100 cm')

ax3.set_ylabel('Soil Moisture')
ax3.set_xlabel('Date')
ax3.legend(loc='upper right')
ax3.grid(True, alpha=0.3)

ax3.xaxis.set_major_locator(
    mdates.MonthLocator(interval=4)
)

ax3.xaxis.set_major_formatter(
    mdates.DateFormatter('%b %Y')
)

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    'Environmental_Data_Science_Line_Plots.png',
    dpi=300,
    bbox_inches='tight'
)

plt.show()

print("Assignment completed successfully!")