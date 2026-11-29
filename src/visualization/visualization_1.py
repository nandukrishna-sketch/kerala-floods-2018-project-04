import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from pathlib import Path

# Setup paths (same as your analysis script)
BASE = Path(__file__).resolve().parents[2]
DATA = BASE / "data" / "processed"
OUT = BASE/ "outputs" / "charts"
OUT.mkdir(parents=True, exist_ok=True)  #

# Load cleaned data
district_df = pd.read_csv(DATA / "district_wise_details_cleaned.csv")
warning_df = pd.read_csv(DATA / "warnings_actual_predicted_cleaned.csv")

# Clean visual theme for all Seaborn charts
sns.set_theme(style="whitegrid")


# 1. RAINFALL VISUALIZATION: Actual vs Normal Rainfall
def plot_rainfall():
    # Reshape data so Seaborn can plot Actual and Normal side-by-side
    df_melted = district_df.melt(
        id_vars="district",
        value_vars=["actual_rainfall_in_mm", "normal_rainfall_in_mm"],
        var_name="Type",
        value_name="Rainfall (mm)"
    )
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df_melted, y="district", x="Rainfall (mm)", hue="Type", palette="Blues_r")
    plt.title("Kerala Floods 2018: Actual vs Normal Rainfall by District")
    plt.tight_layout()
    plt.savefig(OUT / "1_rainfall_comparison.png", dpi=300)
    plt.show()


# 2. FLOOD IMPACT: Fatalities, Landslides, and Damaged Houses
def plot_flood_impact():
    metrics = [
        ("fatalities", "Fatalities by District", "Reds_r"),
        ("no_of_landslides", "Landslides by District", "Oranges_r"),
        ("full_damaged_houses", "Fully Damaged Houses by District", "Purples_r")
    ]
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    for ax, (col, title, color) in zip(axes, metrics):
        data = district_df.sort_values(col, ascending=False)
        sns.barplot(data=data, y="district", x=col, hue="district", palette=color, legend=False, ax=ax)
        ax.set_title(title)
        ax.set_xlabel(col.replace("_", " ").title())
        ax.set_ylabel("")

    plt.tight_layout()
    plt.savefig(OUT / "2_flood_impact.png", dpi=300)
    plt.show()


# 3. RELATIONSHIPS: Correlation Heatmap & Rainfall vs Landslides
def plot_relationships():
    cols = ["actual_rainfall_in_mm", "normal_rainfall_in_mm", "fatalities",
            "no_of_camps", "no_of_landslides", "full_damaged_houses"]

    # A. Correlation Heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(district_df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Correlation Between Rainfall and Flood Impact")
    plt.tight_layout()
    plt.savefig(OUT / "3_correlation_heatmap.png", dpi=300)
    plt.show()

    # B. Scatter Plot (Strongest relationship: Rainfall vs Landslides = 0.89)
    plt.figure(figsize=(7, 5))
    sns.regplot(data=district_df, x="actual_rainfall_in_mm", y="no_of_landslides", color="teal")
    plt.title("Relationship: Actual Rainfall vs Landslides")
    plt.xlabel("Actual Rainfall (mm)")
    plt.ylabel("Number of Landslides")
    plt.tight_layout()
    plt.savefig(OUT / "4_rainfall_vs_landslides.png", dpi=300)
    plt.show()


# 4. WARNING ACCURACY: Actual vs Predicted Heatmap
def plot_warnings():
    order = ["Green", "Yellow", "Orange", "Red"]
    matrix = pd.crosstab(warning_df["actual_rainfall"], warning_df["predicted_rainfall"])
    matrix = matrix.reindex(index=order, columns=order, fill_value=0)

    plt.figure(figsize=(6, 5))
    sns.heatmap(matrix, annot=True, fmt="d", cmap="YlGnBu")
    plt.title("Actual vs Predicted Weather Warnings")
    plt.xlabel("Predicted Warning")
    plt.ylabel("Actual Warning")
    plt.tight_layout()
    plt.savefig(OUT / "5_warning_accuracy.png", dpi=300)
    plt.show()


# 5. INTERACTIVE GEOGRAPHICAL MAP (Plotly)
def plot_kerala_map():
    # Latitude & Longitude for Kerala's 14 districts
    coords = {
        "Idukki": (9.85, 76.97), "Wayanad": (11.68, 76.13), "Malappuram": (11.05, 76.07),
        "Palakkad": (10.78, 76.65), "Kozhikode": (11.25, 75.78), "Pathanamthitta": (9.26, 76.78),
        "Thrissur": (10.52, 76.21), "Kannur": (11.87, 75.37), "Ernakulam": (9.98, 76.29),
        "Kollam": (8.89, 76.61), "Kasaragod": (12.50, 74.98), "Kottayam": (9.59, 76.52),
        "Alappuzha": (9.49, 76.33), "Thiruvananthapuram": (8.52, 76.93)
    }
    map_df = district_df.copy()
    map_df["lat"] = map_df["district"].map(lambda d: coords[d][0])
    map_df["lon"] = map_df["district"].map(lambda d: coords[d][1])

    fig = px.scatter_mapbox(
        map_df, lat="lat", lon="lon",
        size="actual_rainfall_in_mm", color="fatalities",
        hover_name="district",
        hover_data=["actual_rainfall_in_mm", "fatalities", "no_of_landslides"],
        color_continuous_scale="Reds", size_max=30, zoom=6.3,
        mapbox_style="open-street-map",
        title="Kerala Floods 2018: Rainfall (Bubble Size) & Fatalities (Color)"
    )
    fig.write_html(OUT / "6_kerala_interactive_map.html")
    fig.show()


if __name__ == "__main__":
    plot_rainfall()
    plot_flood_impact()
    plot_relationships()
    plot_warnings()
    plot_kerala_map()
    print(f"All charts saved to: {OUT}")