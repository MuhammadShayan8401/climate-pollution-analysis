# U.S. Air Pollution Dashboard (2010–2023)

This is an interactive **Streamlit web application** for visualizing air pollution trends across the United States. It focuses on four major pollutants: **NO₂, O₃, SO₂, and CO**, using data from EPA monitoring stations.  

Understanding these trends helps raise awareness about air quality and its health impacts.

---

## Features

- **Yearly Trends:** Visualizes annual average concentrations of NO₂, O₃, SO₂, and CO.  
- **Monthly / Seasonal Trends:** Shows seasonal variations, highlighting peaks during specific months.  
- **Top 10 Polluted States:** Displays bar charts of the most polluted states for each pollutant (latest year).  
- **Correlation Heatmap:** Explores relationships between different pollutants.  
- **Animated Trends:** State-level animations showing how pollutant concentrations change over the years.  
- **Interactive Map:** Hoverable choropleth map for NO₂ concentrations by state.  
- **Air Pollution Awareness & Tips:** Provides actionable advice for reducing exposure and emissions.

---

## Dataset

The datasets used in this project are **too large to be hosted on GitHub** (each ~380–390 MB, exceeding GitHub's 100 MB file size limit).  

**Files used in this project:**
- `cleaned_air_quality.csv`
- `global_air_pollution_dataset.csv`

### How to obtain the datasets

1. The datasets can be downloaded externally from [ Kaggle]  
2. Once downloaded, place the CSV files in the `data/` folder:

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/username/climate_pollution_analysis.git
cd climate_pollution_analysis

### Running the App
streamlit run app.py

###Contributing

Contributions are welcome! You can improve the dashboard by:
Adding more pollutant
Updating datasets to include recent years
Enhancing interactivity and visualization

###License

This project is MIT Licensed.

###Author

Muhammad Shayan Ahmed
GitHub: https://github.com/MuhammadShayan8401