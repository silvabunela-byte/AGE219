#========DATA CLEANING SCRIPT===========
# 1. Loading of the Pandas Library
import pandas as pd

# 2. Loading the merged file
data = pd.read_csv("general_data_file.csv")

# 3. Assessing the data information
print(data.head())
print(data.info())
print("Missing values per column:")
print(data.isnull().sum())
record_columns = [col for col in data.columns if col != "Source File"]
print("Duplicate rows found:", data.duplicated(subset=record_columns).sum())

# 4. Removing duplicate rows created when the 10 years were merged
# (the "Source File" column is ignored here, since the same reading
# should not be counted twice just because it came from a different year file)
data = data.drop_duplicates(subset=record_columns)

# 5. Filling any missing numeric values with the column median
# (median is used instead of a fixed number since it is not affected by outliers)
numeric_columns = ["Temparature", "Humidity", "Moisture", "Nitrogen", "Potassium", "Phosphorous"]

for column in numeric_columns:
    data[column] = data[column].fillna(data[column].median())

# 6. Correction of the data types
data[numeric_columns] = data[numeric_columns].astype(float)

# 7. Dropping invalid outliers
# Humidity and Moisture are percentages, so they must stay between 0 and 100
data = data[(data["Humidity"] >= 0) & (data["Humidity"] <= 100)]
data = data[(data["Moisture"] >= 0) & (data["Moisture"] <= 100)]

# Nitrogen, Potassium and Phosphorous readings cannot be negative
data = data[(data["Nitrogen"] >= 0) & (data["Potassium"] >= 0) & (data["Phosphorous"] >= 0)]

# 8. Creating the file to store the cleaned data
data.to_csv("cleaned_data_file.csv", index=False)

# 9. Printing the message which will show if the data was cleaned and stored in the required file
print("Rows remaining after cleaning:", len(data))
print("The data was cleaned successfully and stored in the file: cleaned_data_file.csv")
