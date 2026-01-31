
import pandas as pd
import numpy as np
import os

DATA_PATH = r"C:/Users/PC Mart/Desktop/climate_pollution_analysis/data/global_air_pollution_dataset.csv"
OUTPUT_PATH = r"C:/Users/PC Mart/Desktop/climate_pollution_analysis/data/cleaned_air_quality.csv"

df = pd.read_csv(DATA_PATH)
print(" Raw dataset loaded successfully!")

if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)
    print(" Removed unnecessary index column.")

missing_summary = df.isna().sum()
print("\n--- Missing Values Before Cleaning ---")
print(missing_summary[missing_summary > 0])


df = df.dropna(subset=["NO2 Mean", "O3 Mean", "SO2 Mean", "CO Mean"], how="all")


for col in ["SO2 AQI", "CO AQI"]:
    if col in df.columns:
        df[col].fillna(df[col].median(), inplace=True)

print("\n Missing values handled.")

pollutant_cols = ["NO2 Mean", "O3 Mean", "SO2 Mean", "CO Mean"]
for col in pollutant_cols:
    negatives = (df[col] < 0).sum()
    if negatives > 0:
        df.loc[df[col] < 0, col] = np.nan
        print(f"\ Found and replaced {negatives} negative values in {col}.")
df.fillna(df.median(numeric_only=True), inplace=True)

df["Date Local"] = pd.to_datetime(df["Date Local"], errors="coerce")
df["Year"] = df["Date Local"].dt.year
df["Month"] = df["Date Local"].dt.month

print("\ Extracted 'Year' and 'Month' from Date Local.")

df.columns = df.columns.str.strip().str.replace(" ", "_").str.lower()
print(" Standardized column names.")

print("\n--- Cleaned Dataset Overview ---")
print(f"Total Rows: {len(df)}, Total Columns: {df.shape[1]}")
print(df.head(3))

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)
print(f"\n Cleaned dataset saved to: {OUTPUT_PATH}")
