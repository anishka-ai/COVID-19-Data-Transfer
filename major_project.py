import pandas as pd

# Load COVID-19 dataset
data = pd.read_csv("covid_data_small.csv")

# Display first 5 rows
print(data.head())
# Display column names
print("\nColumn Names:")
print(data.columns)

# Display dataset information
print("\nDataset Information:")
print(data.info())
print("\nRequired Columns:")

print(data[['country', 'date', 'total_cases', 'total_deaths']].head())
# Convert date column into datetime format
data['date'] = pd.to_datetime(data['date'])

# Remove rows where total cases are missing
cases_data = data.dropna(subset=['total_cases'])

# Get the latest data for each country
latest_data = cases_data.sort_values('date').groupby('country').tail(1)

# Find top 5 countries
top_5 = latest_data.nlargest(5, 'total_cases')

print("\nTop 5 Countries by Total COVID-19 Cases:")
print(top_5[['country', 'total_cases']].to_string(index=False))
import matplotlib.pyplot as plt

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(top_5['country'], top_5['total_cases'])

plt.title("Top 5 Countries by Total COVID-19 Cases")
plt.xlabel("Countries")
plt.ylabel("Total COVID-19 Cases")

plt.xticks(rotation=30)
plt.tight_layout()

# Display chart
plt.show()
# Save only the latest record of each country
latest_data.to_csv("covid_data_small.csv", index=False)
