from load_csv import load
import matplotlib.pyplot as plt


def main():
    """
    Display the correlation between GDP per capita and life expectancy for 1900.
    """
    # Load both datasets
    gdp_df = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    life_df = load("life_expectancy_years.csv")
    
    if gdp_df is None or life_df is None:
        return
    
    year = "1900"
    
    try:
        # Check if year exists in both datasets
        if year not in gdp_df.columns or year not in life_df.columns:
            print(f"Error: Year {year} not found in one or both datasets")
            return
        
        # Extract data for the year 1900
        gdp_1900 = gdp_df[['country', year]].copy()
        life_1900 = life_df[['country', year]].copy()
        
        # Rename columns for clarity
        gdp_1900.columns = ['country', 'gdp']
        life_1900.columns = ['country', 'life_expectancy']
        
        # Merge the two datasets on country
        merged_df = gdp_1900.merge(life_1900, on='country')
        
        # Remove rows with missing values
        merged_df = merged_df.dropna()
        
        # Create scatter plot
        plt.figure(figsize=(10, 6))
        plt.scatter(merged_df['gdp'], merged_df['life_expectancy'], 
                   alpha=0.6, s=50)
        
        plt.title(f"{year}")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.xscale('log')  # Use log scale for GDP
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"life_expectancy_vs_gdp_{year}.png")
        print(f"Plot saved to life_expectancy_vs_gdp_{year}.png")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
