# Data visualization
# 1. Importation of the Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# 2. Load the analysed data
data = pd.read_csv("statistical_analysed_data.csv")

# PLOT 1: TREND ANALYSIS : Show how Humidity changes across observations.
# X-axis : Sample Number
# Y-axis : Humidity (%)

plt.figure(figsize=(10, 6))

plt.plot(
    data.index,
    data["Humidity"],
    color="green",
    linewidth=1.5,
    label="Humidity"
)

plt.title("Trend of Humidity Across Field Samples")
plt.xlabel("Sample Number")
plt.ylabel("Humidity (%)")

plt.grid(True)
plt.legend()

plt.savefig("trend_analysis_plot.png")
plt.show()

# PLOT 2: CATEGORICAL COMPARISON : Compare average moisture among Crop Types.
# Objective:
# Compare average moisture among Crop Types.
# X-axis : Crop Type
# Y-axis : Average Moisture (%)

# Calculate mean moisture for each crop type
mean_moisture = data.groupby("Crop Type")["Moisture"].mean().sort_values()

plt.figure(figsize=(9, 6))

mean_moisture.plot(
    kind="bar",
    color="orange"
)

plt.title("Average Soil Moisture by Crop Type")
plt.xlabel("Crop Type")
plt.ylabel("Average Moisture (%)")
plt.xticks(rotation=45)

plt.grid(True, axis="y")
plt.tight_layout()

plt.savefig("categorical_comparison_plot.png")
plt.show()

# PLOT 3: CORRELATION PLOT : Examine relationship between Nitrogen and Moisture.
# X-axis : Nitrogen
# Y-axis : Moisture (%)
# Includes:
# - Scatter Plot
# - Regression (Trend) Line

# Calculate linear regression
slope, intercept, r_value, p_value, std_error = stats.linregress(
    data["Nitrogen"],
    data["Moisture"]
)

# Create regression line values
regression_line = slope * data["Nitrogen"] + intercept

plt.figure(figsize=(10, 6))

# Scatter points
plt.scatter(
    data["Nitrogen"],
    data["Moisture"],
    alpha=0.5,
    label="Observed Data"
)

# Trend line
plt.plot(
    data["Nitrogen"],
    regression_line,
    color="red",
    linewidth=2,
    label=f"Trend Line (R² = {r_value**2:.3f})"
)

plt.title("Relationship Between Nitrogen Level and Soil Moisture")
plt.xlabel("Nitrogen")
plt.ylabel("Moisture (%)")

plt.grid(True)
plt.legend()

plt.savefig("correlation_plot.png")
plt.show()

# PLOT 4: NUTRIENT PROFILE : Compare average Nitrogen, Potassium and Phosphorous by Soil Type.
# X-axis : Soil Type
# Y-axis : Average Nutrient Level

nutrient_by_soil = data.groupby("Soil Type")[["Nitrogen", "Potassium", "Phosphorous"]].mean()

nutrient_by_soil.plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("Average Soil Nutrients (N, P, K) by Soil Type")
plt.xlabel("Soil Type")
plt.ylabel("Average Nutrient Level")
plt.xticks(rotation=45)

plt.grid(True, axis="y")
plt.tight_layout()

plt.savefig("nutrient_profile_plot.png")
plt.show()

print("\nVisualization Completed Successfully!")
print("Files Saved:")
print("1. trend_analysis_plot.png")
print("2. categorical_comparison_plot.png")
print("3. correlation_plot.png")
print("4. nutrient_profile_plot.png")
