import matplotlib.pyplot as plt
import pandas as pd
from load_csv import load


def to_number(value) -> float:
    """Convert strings like '1.2k' or '3M' to numbers."""
    value = str(value)
    if value.endswith("B"):
        return float(value[:-1]) * 1_000_000_000
    if value.endswith("M"):
        return float(value[:-1]) * 1_000_000
    if value.endswith("k"):
        return float(value[:-1]) * 1_000
    return float(value)


def main():
    """Plot life expectancy against GDP per person for 1900."""
    income_file = (
        "income_per_person_gdppercapita_"
        "ppp_inflation_adjusted.csv"
    )
    income_df = load(income_file)
    life_df = load("life_expectancy_years.csv")
    if income_df is None or life_df is None:
        print("Error loading one or both datasets.")
        return
    try:
        income_1900 = income_df[["country", "1900"]]
        life_1900 = life_df[["country", "1900"]]
        merged = pd.merge(income_1900, life_1900, on="country",
                          suffixes=("_gdp", "_life"))
        merged = merged.dropna()

        gdp = merged["1900_gdp"].apply(to_number)
        life = merged["1900_life"].astype(float)

        plt.scatter(gdp, life)
        plt.xscale("log")
        plt.title("1900")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.legend()
        plt.show()
    except Exception as e:
        print(f"Error during processing: {e}")


if __name__ == "__main__":
    main()
