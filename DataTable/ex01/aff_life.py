import matplotlib.pyplot as plt
from load_csv import load


def main():
    df = load("life_expectancy_years.csv")
    try:
        country = df[df["country"] == "Lebanon"]
        years = df.columns[1:].astype(int)
        values = country.iloc[0][1:].astype(float)

        plt.plot(years, values)
        plt.title("Life Expectancy in Lebanon")
        plt.xlabel("Year")
        plt.ylabel("Life Expectancy")
        plt.show()

    except Exception as e:
        print(f"Error filtering country {e}")


if __name__ == "__main__":
    main()
