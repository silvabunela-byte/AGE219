#========DATA MERGING SCRIPT===========
# This script combines 10 years of agricultural field data (year1.csv - year10.csv)
# into a single file for cleaning and analysis.

# 1. Importing the libraries needed
import pandas as pd   # for reading and combining the csv files
import glob            # for finding all files that match a naming pattern

# 2. Finding all the yearly data files in the folder
# (all files are named year1.csv, year2.csv, ... year10.csv)
yearly_files = glob.glob("year*.csv")
print(f"Found {len(yearly_files)} yearly data files to merge.")

# 3. Reading every file into a list of DataFrames
# I also tag each record with the year file it came from, so the
# source can still be traced back after merging.
list_of_data = []

for file in yearly_files:
    year_df = pd.read_csv(file)
    year_df["Source File"] = file
    list_of_data.append(year_df)

# 4. Combining all 10 years of data into one DataFrame
merged_data = pd.concat(list_of_data, ignore_index=True)

# 5. Quick check on the merged data before saving
print("Shape of merged data:", merged_data.shape)
print(merged_data.head())

# 6. Saving the merged data into one file
merged_data.to_csv("general_data_file.csv", index=False)

print("The 10 yearly files were merged successfully into: general_data_file.csv")
