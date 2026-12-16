import matplotlib.pyplot as plt
from load_csv import load


def to_number(value) -> float:
    """Convert strings like '3.2M' or '850k' to numbers."""

    value = str(value)
    if value.endswith("B"):
        return float(value[:-1]) * 1_000_000_000
    if value.endswith("M"):
        return float(value[:-1]) * 1_000_000
    if value.endswith("k"):
        return float(value[:-1]) * 1_000
    return float(value)


def country_population(df, country_name):
    """Return years and population values (1800-2050) for a country."""

    country = df[df["country"] == country_name]
    values = country.iloc[0]["1800":"2050"].apply(to_number)
    years = values.index.astype(int)
    return years, values


def main():
    df = load("population_total.csv")
    if df is None:
        return
    try:
        years_1, pop_1 = country_population(df, "Lebanon")
        years_2, pop_2 = country_population(df, "France")

        plt.plot(years_1, pop_1, label="Lebanon")
        plt.plot(years_2, pop_2, label="France")
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.legend()
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
