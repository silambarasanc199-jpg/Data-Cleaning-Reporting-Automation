import pandas as pd

# Load dataset
data = pd.read_csv("data.csv")

print("Original Data:")
print(data)

# Remove duplicates
data = data.drop_duplicates()

# Handle missing values
data = data.fillna("Not Available")

# Save cleaned data
data.to_csv("cleaned_data.csv", index=False)

# Generate report
print("\nCleaning Completed")
print("Total Rows:", len(data))
print("\nReport:")
print(data.describe(include="all"))