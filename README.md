# AGE219 Capstone Project: Soil Moisture and Crop Nutrient Analysis

**Author:** Silva Seni Bunela — AGE/D/2024/0003
**Course:** AGE 219 — Basics of Computer Programming
**Instructor:** Dr. Kadeghe Fue
**Institution:** Sokoine University of Agriculture (SUA)

## Problem Statement
Soil moisture is a key factor in irrigation planning, but it is affected by many
variables at once — temperature, humidity, soil type, and nutrient levels. This
project investigates whether soil moisture can be explained by Nitrogen,
Phosphorous, and Humidity levels, and whether moisture differs significantly
across crop types. The goal is to identify which factors are worth monitoring
most closely for precision irrigation decisions.

## Data Source
10 tabular files (`year1.csv` – `year10.csv`), each representing one year of
field readings across multiple farm blocks: Temperature, Humidity, Moisture,
Soil Type, Crop Type, Nitrogen, Potassium, Phosphorous, and Fertilizer Name.
All the data are collected fromKaggle link.

## Methodology
1. **Merging** (`data_merging_file.py`) — combined all 10 yearly files into one
   Pandas DataFrame using `glob` and `pd.concat()`.
2. **Cleaning** (`data_cleaning_script.py`) — removed 255 duplicate records,
   imputed missing values with the median, corrected data types, and dropped
   invalid outliers (e.g. Humidity/Moisture outside 0–100%).
3. **Analysis** (`statistical_analysis.py`) — used NumPy to convert Temperature
   to Celsius, and SciPy to calculate Pearson correlations (Nitrogen vs
   Moisture, Phosphorous vs Moisture), a linear regression (Humidity
   predicting Moisture), and a one-way ANOVA (Moisture across Crop Types).
4. **Visualization** (`data_Visualization.py`) — plotted the results with
   Matplotlib.

## Results & Conclusion

**Trend of Humidity across field samples:**
![Trend Analysis](trend_analysis_plot.png)

**Average Moisture by Crop Type:**
![Categorical Comparison](categorical_comparison_plot.png)

**Nitrogen vs Moisture, with regression line:**
![Correlation Plot](correlation_plot.png)

**Average N, P, K by Soil Type:**
![Nutrient Profile](nutrient_profile_plot.png)

Nitrogen showed a statistically significant (but weak) negative correlation
with Moisture, while Phosphorous showed no significant relationship. Humidity
was a statistically significant but very weak predictor of Moisture
(R² ≈ 0.004). Moisture did not differ significantly across crop types
(ANOVA p > 0.05). This suggests that, in this dataset, soil moisture is not
strongly explained by any single nutrient or crop type alone, and irrigation
planning likely needs to draw on additional sensor variables not captured here.

## How to Run
```bash
pip install pandas numpy scipy matplotlib
python data_merging_file.py
python data_cleaning_script.py
python statistical_analysis.py
python data_Visualization.py
```

---
@kadefue
