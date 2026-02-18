#!/usr/bin/env python3
"""
Helper script to check if required datasets are available.
"""

import os


def check_datasets():
    """Check if required CSV datasets exist."""
    required_files = [
        "life_expectancy_years.csv",
        "population_total.csv",
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    ]
    
    print("Checking for required datasets...\n")
    
    all_found = True
    for filename in required_files:
        if os.path.exists(filename):
            print(f"✓ {filename} - Found")
        else:
            print(f"✗ {filename} - Missing")
            all_found = False
    
    if all_found:
        print("\n✓ All datasets are available!")
    else:
        print("\n✗ Some datasets are missing.")
        print("\nPlease download the missing files from:")
        print("https://www.gapminder.org/data/")
        print("\nSearch for:")
        print("- Life expectancy at birth")
        print("- Population, total")
        print("- Income per person (GDP/capita, PPP$ inflation-adjusted)")
    
    return all_found


def main():
    """Main function."""
    check_datasets()


if __name__ == "__main__":
    main()
