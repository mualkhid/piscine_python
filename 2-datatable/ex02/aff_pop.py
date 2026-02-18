from load_csv import load
import matplotlib.pyplot as plt
import numpy as np


def convert_population(value):
    """
    Convert population values with M (millions) or K (thousands) suffix to numbers.
    
    Args:
        value: String or numeric value
        
    Returns:
        Float value in standard form
    """
    if isinstance(value, str):
        value_upper = value.upper()
        if 'M' in value_upper:
            return float(value.replace('M', '').replace('m', '')) * 1e6
        elif 'K' in value_upper:
            return float(value.replace('K', '').replace('k', '')) * 1e3
    return float(value)


def main():
    """
    Compare population between two countries from 1800 to 2050.
    """
    # Load the dataset
    df = load("population_total.csv")
    
    if df is None:
        return
    
    # Select countries (Change these to your campus country and comparison)
    country1 = "United Arab Emirates"
    country2 = "Belgium"
    
    try:
        # Get the rows for the selected countries
        country1_data = df[df['country'] == country1]
        country2_data = df[df['country'] == country2]
        
        if country1_data.empty:
            print(f"Error: Country '{country1}' not found in dataset")
            return
        if country2_data.empty:
            print(f"Error: Country '{country2}' not found in dataset")
            return
        
        # Filter columns for years between 1800 and 2050
        year_columns = [col for col in df.columns if col != 'country' 
                       and col.isdigit() and 1800 <= int(col) <= 2050]
        
        # Extract years and population values
        years = [int(year) for year in year_columns]
        
        # Convert population values
        pop1 = [convert_population(country1_data.iloc[0][col]) 
                for col in year_columns]
        pop2 = [convert_population(country2_data.iloc[0][col]) 
                for col in year_columns]
        
        # Create the plot
        plt.figure(figsize=(12, 6))
        plt.plot(years, pop1, label=country1, linewidth=2)
        plt.plot(years, pop2, label=country2, linewidth=2)
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.legend(loc='lower right')
        plt.grid(True, alpha=0.3)
        
        # Format y-axis to show values in millions
        ax = plt.gca()
        ax.yaxis.set_major_formatter(plt.FuncFormatter(
            lambda x, p: f'{int(x/1e6)}M' if x >= 1e6 else f'{int(x/1e3)}K'
        ))
        
        plt.tight_layout()
        plt.savefig(f"{country1}_vs_{country2}_population.png")
        print(f"Plot saved to {country1}_vs_{country2}_population.png")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
