
import pandas as pd
from pathlib import Path


# Project folder
BASE_DIR = Path(__file__).resolve().parents[2]

# Processed data folder
DATA_DIR = BASE_DIR / "data" / "processed"


def load_data():

    district_file = DATA_DIR / "district_wise_details_cleaned.csv"
    warning_file = DATA_DIR / "warnings_actual_predicted_cleaned.csv"

    district_df = pd.read_csv(district_file)
    warning_df = pd.read_csv(warning_file)

    return district_df, warning_df


def analyze_rainfall(district_df):

    print("\n1. DISTRICT-WISE RAINFALL ANALYSIS")
    print("----------------------------------")

    rainfall = district_df.sort_values(
        by="actual_rainfall_in_mm",
        ascending=False
    )

    print(rainfall[
        ["district", "actual_rainfall_in_mm", "normal_rainfall_in_mm"]
    ].to_string(index=False))


def analyze_fatalities(district_df):

    print("\n2. DISTRICT-WISE FATALITIES")
    print("---------------------------")

    result = district_df.sort_values(
        by="fatalities",
        ascending=False
    )

    print(result[["district", "fatalities"]].to_string(index=False))

    print("\nTotal Fatalities:", district_df["fatalities"].sum())


def analyze_landslides(district_df):

    print("\n3. DISTRICT-WISE LANDSLIDES")
    print("---------------------------")

    result = district_df.sort_values(
        by="no_of_landslides",
        ascending=False
    )

    print(result[["district", "no_of_landslides"]].to_string(index=False))

    print("\nTotal Landslides:", district_df["no_of_landslides"].sum())


def analyze_damaged_houses(district_df):

    print("\n4. FULLY DAMAGED HOUSES")
    print("-----------------------")

    result = district_df.sort_values(
        by="full_damaged_houses",
        ascending=False
    )

    print(result[
        ["district", "full_damaged_houses"]
    ].to_string(index=False))

    print(
        "\nTotal Fully Damaged Houses:",
        district_df["full_damaged_houses"].sum()
    )


def analyze_correlation(district_df):

    print("\n5. CORRELATION ANALYSIS")
    print("-----------------------")

    columns = [
        "actual_rainfall_in_mm",
        "normal_rainfall_in_mm",
        "fatalities",
        "no_of_camps",
        "no_of_landslides",
        "full_damaged_houses"
    ]

    correlation_matrix = district_df[columns].corr()

    print(correlation_matrix.round(2).to_string())


def analyze_warnings(warning_df):

    print("\n6. ACTUAL VS PREDICTED WARNING ANALYSIS")
    print("---------------------------------------")

    comparison = pd.crosstab(
        warning_df["actual_rainfall"],
        warning_df["predicted_rainfall"]
    )

    print(comparison)

    matching = (
        warning_df["actual_rainfall"]
        == warning_df["predicted_rainfall"]
    ).sum()

    total = len(warning_df)

    percentage = (matching / total) * 100

    print("\nTotal Records:", total)
    print("Matching Records:", matching)
    print("Non-Matching Records:", total - matching)
    print("Category Matching Percentage:", round(percentage, 2), "%")


def run_analysis():

    print("\nKERALA FLOODS 2018 - DATA ANALYSIS")
    print("=================================")

    district_df, warning_df = load_data()

    print("\nDistrict Dataset Shape:", district_df.shape)
    print("Warning Dataset Shape:", warning_df.shape)

    analyze_rainfall(district_df)
    analyze_fatalities(district_df)
    analyze_landslides(district_df)
    analyze_damaged_houses(district_df)
    analyze_correlation(district_df)
    analyze_warnings(warning_df)

    print("\nANALYSIS COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    run_analysis()
