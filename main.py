import pandas as pd

# Load the cleaned dataset
df_clean = pd.read_csv('spotify_data clean.csv')

# Or, load the raw track data if you prefer
df_raw = pd.read_csv('track_data_final.csv')

# Display the first few rows to inspect the data
print("Cleaned Data:")
print(df_clean.head())

print("\nRaw Track Data:")
print(df_raw.head())
