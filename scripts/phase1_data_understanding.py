
# Project: Global Climate & Air Pollution Trends (2010–2023)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


file_path = "C:/Users/PC Mart/Desktop/climate_pollution_analysis/data/global_air_pollution_dataset.csv"  
df = pd.read_csv(file_path)

print(" Dataset loaded successfully!")
print("\n--- Basic Info ---")
print(df.info())

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Statistical Summary ---")
print(df.describe())

pollutants = ['NO2 Mean', 'O3 Mean', 'SO2 Mean', 'CO Mean']
available = [col for col in pollutants if col in df.columns]
print(f"\nAvailable pollutant columns: {available}")

if available:
    df[available].hist(figsize=(10, 8), bins=30)
    plt.suptitle("Distributions of Major Pollutants (2010–2023)")
    plt.tight_layout()
    plt.show()

if 'NO2 Mean' in df.columns:
    plt.figure(figsize=(10,6))
    sns.histplot(df['NO2 Mean'], kde=True, bins=30, color="skyblue")
    plt.title('Distribution of NO₂ Concentrations')
    plt.xlabel('NO₂ (parts per billion)')
    plt.ylabel('Frequency')
    plt.show()

if 'Country' in df.columns and 'NO2 Mean' in df.columns:
    fig = px.choropleth(
        df,
        locations="Country",
        locationmode="country names",
        color="NO2 Mean",
        title="Global NO₂ Concentrations (Average)",
        color_continuous_scale="RdYlGn_r"
    )
    fig.show()

print("\n--- Dataset Overview ---")
print(f"Total Rows: {df.shape[0]}, Total Columns: {df.shape[1]}")

if 'Year' in df.columns:
    print(f"Years Covered: {df['Year'].min()} - {df['Year'].max()}")

if 'Country' in df.columns:
    print(f"Unique Countries: {df['Country'].nunique()}")
