import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("visuals", exist_ok=True)
# Load dataset
df = pd.read_csv("dataset.csv")

print("First 5 rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df.fillna("Unknown", inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

print("\nCleaned Dataset Info:")
print(df.info())

# Visualization 1
plt.figure(figsize=(8,5))
sns.countplot(x='type', data=df)
plt.title("Content Type Distribution")
plt.savefig("visuals/type_distribution.png")
plt.show()

# Visualization 2
plt.figure(figsize=(10,5))
df['release_year'].value_counts().sort_index().plot()
plt.title("Release Year Trend")
plt.savefig("visuals/release_trend.png")
plt.show()

print("Project completed successfully!")