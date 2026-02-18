import pandas as pd


def load(path: str) -> pd.DataFrame:
    """
    Load a CSV file and return a pandas DataFrame.
    
    Args:
        path: Path to the CSV file
        
    Returns:
        DataFrame if successful, None otherwise
    """
    try:
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {path}")
        return None
    except pd.errors.EmptyDataError:
        print("Error: The file is empty")
        return None
    except pd.errors.ParserError:
        print("Error: Unable to parse the file")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    """Test the load function."""
    df = load("life_expectancy_years.csv")
    if df is not None:
        print(df)


if __name__ == "__main__":
    main()
