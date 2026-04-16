import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os

# 1. Setup the Path
script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, 'temperature.csv')

# 2. Load the dataset
try:
    df = pd.read_csv(file_path, parse_dates=['datetime']) # 
    print("File loaded successfully!")
except FileNotFoundError:
    print(f"Error: Could not find 'temperature.csv' at {file_path}")
    sys.exit() # This prevents 'df is not defined' error later 

# 3. Clean and Prepare (Using Vancouver as an example)
city = 'Vancouver' 
weather_df = df[['datetime', city]].dropna() # 
weather_df.rename(columns={city: 'temperature'}, inplace=True)

# 4. Basic Analysis [cite: 81, 82]
weather_df['date'] = weather_df['datetime'].dt.date
daily_avg = weather_df.groupby('date')['temperature'].mean()

# 5. Visualization [cite: 84]
plt.figure(figsize=(12, 5))
plt.plot(daily_avg.index, daily_avg.values, color='orange')
plt.title(f'Daily Temperature Trends: {city}')
plt.ylabel('Temperature')
plt.show()