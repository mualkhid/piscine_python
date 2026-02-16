import sys
from ft_filter import ft_filter


def main():
    """
    Main function to filter words from a string based on length.
    
    Accepts two arguments: a string (S) and an integer (N).
    Outputs a list of words from S that have a length greater than N.
    """
    args = sys.argv[1:]
    
    if len(args) != 2:
        raise AssertionError("the arguments are bad")
    
    try:
        text = args[0]
        n = int(args[1])
        
        # Check if first argument is a string
        if not isinstance(text, str):
            raise AssertionError("the arguments are bad")
        
        # Split text into words
        words = text.split()
        
        # Filter words with length > n using lambda and list comprehension
        result = ft_filter(lambda word: len(word) > n, words)
        
        print(result)
        
    except (ValueError, TypeError):
        raise AssertionError("the arguments are bad")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
