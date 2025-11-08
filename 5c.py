import matplotlib.pyplot as plt
import pandas as pd

# Create time-series data
dates = pd.date_range('2025-01-01', periods=10)
values = [5, 6, 8, 7, 6, 9, 12, 10, 9, 11]

plt.figure(figsize=(8, 4))
plt.plot(dates, values, marker='o')

plt.title("Time-Series Data")
plt.xlabel("Date")
plt.ylabel("Value")
plt.grid(True)

# Format x-axis dates
plt.gcf().autofmt_xdate()  # Auto rotate date labels
plt.show()
