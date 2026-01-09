import pandas as pd
import matplotlib.pyplot as plt


# Load dataset
df = pd.read_csv("Applied Machine Learning DS - Cleaned DS.csv")

# Clean or standardize the time-of-day column
df['time'] = df['time (Morning/Afternoon/Evening/Night)'].str.strip().str.capitalize()

# Count accidents per time-of-day category
counts = df['time'].value_counts().reindex(["Morning", "Afternoon", "Evening", "Night"])

# Create the bar chart
plt.figure(figsize=(8,5))
counts.plot(kind='bar')

plt.title("Accident Counts by Time of Day")
plt.xlabel("Time of Day")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=0)
plt.tight_layout()

# Save image 
plt.savefig("accidents_by_time_of_day.png", dpi=300)

plt.show()
