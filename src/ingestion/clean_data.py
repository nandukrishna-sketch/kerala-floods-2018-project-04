import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = BASE_DIR / "data/raw"
PROCESSED_DATA_DIR = BASE_DIR / "data/processed"
district_df = pd.read_csv(RAW_DATA_DIR / "district_wise_details.csv")
warning_df = pd.read_csv(RAW_DATA_DIR / "warnings_actual_predicted.csv")
print("District Dataset:", district_df.shape)
print("Warning Dataset:", warning_df.shape)
district_mapping = {
    "Kasaragode": "Kasaragod",
    "Kozhikkode": "Kozhikode"
}
district_df["district"] = district_df["district"].replace(district_mapping)
warning_df["district"] = warning_df["district"].replace(district_mapping)
print("Dristrict Details:")
print(sorted(district_df["district"].unique()))
print("Warning Details:")
print(sorted(warning_df["district"].unique()))

print("missing values in district dataset:")
print(district_df.isnull().sum())
print("missing values in warning dataset:")
print(warning_df.isnull().sum())

print("duplicate values in district dataset:")
print(district_df.duplicated().sum())
print("duplicate rows in warning dataset:")
print(warning_df.duplicated().sum())

print("District Dataset Data Types:")
print(district_df.dtypes)
print("Warning Dataset Data Types:")
print(warning_df.dtypes)

print("actual rainfall sample :")
print(warning_df["actual_rainfall"].head(10).tolist())
print("predicted rainfall sample :")
print(warning_df["predicted_rainfall"].head(10).tolist())

print("data sample:")
print(warning_df["date"].head(10).tolist())

warning_df["date"] = pd.to_datetime(
    warning_df["date"],
    format="%m/%d/%Y"
)
print("date data type after conversion:")
print(warning_df["date"].dtype)
print("actual rainfall categories :")
print(warning_df["actual_rainfall"].unique())
print("predicted rainfall categories :")
print(warning_df["predicted_rainfall"].unique())

print("district validation:")
district_set = set(district_df["district"])
warning_district_set = set(warning_df["district"])

print("districts missing in warning dataset:")
print(district_set - warning_district_set)

print("districts missing in district dataset:")
print(warning_district_set - district_set)

print("numeric validation:")

numeric_columns = [
    "fatalities",
    "no_of_camps",
    "actual_rainfall_in_mm",
    "normal_rainfall_in_mm",
    "no_of_landslides",
    "full_damaged_houses"
]

print("negative values in district dataset:")
print((district_df[numeric_columns] < 0).sum())

print("Rainfall Range Validation:")

print("Minimum Actual Rainfall:")
print(district_df["actual_rainfall_in_mm"].min())

print("Maximum Actual Rainfall:")
print(district_df["actual_rainfall_in_mm"].max())

print("Minimum Normal Rainfall:")
print(district_df["normal_rainfall_in_mm"].min())

print("Maximum Normal Rainfall:")
print(district_df["normal_rainfall_in_mm"].max())

print("Warning Date Validation:")

print("Minimum Warning Date:")
print(warning_df["date"].min())

print("Maximum Warning Date:")
print(warning_df["date"].max())

print("Invalid Dates:")
print(warning_df["date"].isnull().sum())
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

district_df.to_csv(
    PROCESSED_DATA_DIR / "district_wise_details_cleaned.csv",
    index=False
)

warning_df.to_csv(
    PROCESSED_DATA_DIR / "warnings_actual_predicted_cleaned.csv",
    index=False
)

print("Cleaned datasets saved successfully!")