""" Visualize time-series data and customize labels and date formats. 
 """

# ...existing code...
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt

np.random.seed(42)  # reproducible

# Sample time-series data 
dates = pd.to_datetime(pd.date_range(start='2024-01-01', periods=100, freq='D')) 
sales_data = np.random.randint(100, 500, size=100) + np.sin(np.arange(100) * 0.2) * 50 
df = pd.DataFrame({'Date': dates, 'Sales': sales_data}) 
df = df.set_index('Date') 

# Use pandas' built-in plotting for automatic date formatting 
ax = df.plot(y='Sales', figsize=(12, 6), title='Daily Sales Over Time')  
ax.set_xlabel('Date')
ax.set_ylabel('Sales')
plt.tight_layout()
plt.show()
