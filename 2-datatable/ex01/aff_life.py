from load_csv import load
import matplotlib.pyplot as plt


def main():
    """
    Display life expectancy projections for a specific country.
    """
    # Load the dataset
    df = load("life_expectancy_years.csv")
    
    if df is None:
        return
    
    # Select country (Change this to your campus country)
    country = "United Arab Emirates"
    
    try:
        # Get the row for the selected country
        country_data = df[df['country'] == country]
        
        if country_data.empty:
            print(f"Error: Country '{country}' not found in dataset")
            return
        
        # Extract years and life expectancy values
        years = country_data.columns[1:].astype(int)
        life_expectancy = country_data.iloc[0, 1:].values
        
        # Create the plot
        plt.figure(figsize=(12, 6))
        plt.plot(years, life_expectancy, linewidth=2)
        plt.title(f"{country} Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"{country}_life_expectancy.png")
        print(f"Plot saved to {country}_life_expectancy.png")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
