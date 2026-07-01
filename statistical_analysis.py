# This is script for the statistical analysis
# 1. Importing of the Libraries in the data analysis code
import pandas as pd
import numpy as np
from scipy import stats

# 2. Loading of the cleaned data file
data = pd.read_csv("cleaned_data_file.csv")

# 3. Using groupby() for data Aggregation
# Average soil condition and nutrient levels for each Crop Type
mean_by_crop = data.groupby("Crop Type")[["Temparature", "Humidity", "Moisture",
                                           "Nitrogen", "Potassium", "Phosphorous"]].mean()
print("\nAverage readings per Crop Type:")
print(mean_by_crop)

# 4. Using numpy for a vectorised conversion of Temperature to Celsius
data["Temparature_Celsius"] = np.round((data["Temparature"] - 32) * (5 / 9), 2)

# 5. Scipy statistical analysis

# 5.1. Correlation between Nitrogen and Moisture
corr_n, p_n = stats.pearsonr(data["Nitrogen"], data["Moisture"])
print("\nCorrelation between Nitrogen and Moisture")
print("Correlation coefficient =", round(corr_n, 3))
print("P-value =", p_n)

# 5.2. Correlation between Phosphorous and Moisture
corr_p, p_p = stats.pearsonr(data["Phosphorous"], data["Moisture"])
print("\nCorrelation between Phosphorous and Moisture")
print("Correlation coefficient =", round(corr_p, 3))
print("P-value =", p_p)

# 5.3. Linear Regression
# "Does soil moisture significantly vary across Crop Types, and can Humidity
#  predict soil Moisture on the farm?"
slope, intercept, r_value, p_value, std_error = stats.linregress(data["Humidity"], data["Moisture"])
print("\nLinear Regression (Humidity predicting Moisture)")
print("Slope =", slope)
print("Intercept =", intercept)
print("R-squared =", r_value ** 2)
print("P-value =", p_value)

# 5.4. Test whether soil moisture varies across different crop types
# 5.4.1 One-way ANOVA

# Create one moisture group for each crop type
groups = []

for crop in data["Crop Type"].unique():
    groups.append(data[data["Crop Type"] == crop]["Moisture"])

F_statistic, p_value_anova = stats.f_oneway(*groups)

print("\nANOVA Test (Moisture across Crop Types)")
print("F-statistic =", F_statistic)
print("P-value =", p_value_anova)

# 5.5. Interpretation

print("\nINTERPRETATION")

if p_value_anova < 0.05:
    print("There is a statistically significant difference")
    print("in soil moisture among different crop types.")
else:
    print("There is NO statistically significant difference")
    print("in soil moisture among different crop types.")

if p_n < 0.05:
    print("\nNitrogen is significantly related to Moisture.")
else:
    print("\nNitrogen is NOT significantly related to Moisture.")

if p_p < 0.05:
    print("Phosphorous is significantly related to Moisture.")
else:
    print("Phosphorous is NOT significantly related to Moisture.")

# 6. Save the updated dataset
data.to_csv("statistical_analysed_data.csv", index=False)
print("\nAnalysis Completed")
