import sys
import os
from time import time


def ft_tqdm(lst: range) -> None: # type: ignore
    """
    Custom implementation of tqdm progress bar.
    
    Args:
        lst: An iterable (range) to iterate over
        
    Yields:
        Elements from the iterable while displaying progress
    """
    total = len(lst)
    start_time = time()
    
    # Get terminal width
    try:
        term_width = os.get_terminal_size().columns
    except OSError:
        term_width = 80
    
    for i, item in enumerate(lst, 1):
        yield item
        
        # Calculate progress
        percent = (i / total) * 100
        elapsed = time() - start_time
        rate = i / elapsed if elapsed > 0 else 0
        
        # Calculate bar length
        prefix = f"{percent:3.0f}%"
        suffix = f" {i}/{total}"
        bar_length = term_width - len(prefix) - len(suffix) - 10
        
        if bar_length > 0:
            filled = int(bar_length * i / total)
            bar = '=' * filled + '>' if filled < bar_length else '=' * bar_length
            bar = bar.ljust(bar_length)
            
            # Print progress bar
            sys.stdout.write(f'\r{prefix}|[{bar}]|{suffix}')
            sys.stdout.flush()
    
    # Final newline
    sys.stdout.write('\n')
    sys.stdout.flush()
