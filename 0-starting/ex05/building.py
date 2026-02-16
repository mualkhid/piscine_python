import sys
import string


def count_characters(text):
    """
    Count different types of characters in a string.
    
    Args:
        text: The string to analyze
    
    Returns:
        A dictionary with counts of each character type
    """
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    punctuation = sum(1 for c in text if c in string.punctuation)
    spaces = sum(1 for c in text if c.isspace())
    digits = sum(1 for c in text if c.isdigit())
    
    return {
        'total': len(text),
        'upper': upper,
        'lower': lower,
        'punctuation': punctuation,
        'spaces': spaces,
        'digits': digits
    }


def main():
    """Main function to handle command line arguments and display results."""
    args = sys.argv[1:]
    
    if len(args) > 1:
        raise AssertionError("more than one argument is provided")
    elif len(args) == 0:
        print("What is the text to count?")
        text = sys.stdin.read()
    else:
        text = args[0]
    
    counts = count_characters(text)
    
    print(f"The text contains {counts['total']} characters:")
    print(f"{counts['upper']} upper letters")
    print(f"{counts['lower']} lower letters")
    print(f"{counts['punctuation']} punctuation marks")
    print(f"{counts['spaces']} spaces")
    print(f"{counts['digits']} digits")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
