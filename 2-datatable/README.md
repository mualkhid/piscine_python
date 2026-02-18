# DataTable Exercises

This directory contains solutions for the DataTable exercises.

## Required Datasets

You need to download the following CSV files from [Gapminder](https://www.gapminder.org/data/):

1. **life_expectancy_years.csv** - Life expectancy at birth (years)
2. **population_total.csv** - Total population
3. **income_per_person_gdppercapita_ppp_inflation_adjusted.csv** - GDP per capita (PPP$ inflation-adjusted)

### Quick Download (if available at Gapminder)

Visit https://www.gapminder.org/data/ and search for:
- "Life expectancy" → Download as CSV
- "Population" → Download as CSV  
- "Income per person" → Download as CSV

Place these files in the root of the `2-datatable` directory or in each exercise directory where needed.

## Exercise Structure

### Exercise 00: Load my Dataset
- **Directory**: `ex00/`
- **Files**: `load_csv.py`
- **Description**: Load a CSV file and display its dimensions

### Exercise 01: Draw my country
- **Directory**: `ex01/`
- **Files**: `load_csv.py`, `aff_life.py`
- **Description**: Display life expectancy projections for a specific country
- **Note**: Edit `aff_life.py` to change the country (default: France)

### Exercise 02: Compare my country
- **Directory**: `ex02/`
- **Files**: `load_csv.py`, `aff_pop.py`
- **Description**: Compare population between two countries (1800-2050)
- **Note**: Edit `aff_pop.py` to change countries (default: France vs Belgium)

### Exercise 03: Draw my year
- **Directory**: `ex03/`
- **Files**: `load_csv.py`, `projection_life.py`
- **Description**: Show correlation between GDP and life expectancy for 1900

## Requirements

Install required packages:
```bash
pip install pandas matplotlib
```

## Running the Exercises

```bash
# Exercise 00
cd ex00
python load_csv.py

# Exercise 01
cd ex01
python aff_life.py

# Exercise 02
cd ex02
python aff_pop.py

# Exercise 03
cd ex03
python projection_life.py
```

## Notes

- Make sure CSV files are accessible from the exercise directories
- You can modify the country names in ex01 and ex02 to match your campus location
- The population values in the CSV might have 'M' (millions) or 'K' (thousands) suffixes
- Exercise 03 uses a logarithmic scale for GDP visualization
