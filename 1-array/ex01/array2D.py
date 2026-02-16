def slice_me(family: list, start: int, end: int) -> list:
    """
    Slices a 2D array and prints its shape before and after.
    
    Args:
        family: 2D list to slice
        start: Start index for slicing
        end: End index for slicing
    
    Returns:
        Sliced 2D list
    
    Raises:
        AssertionError: If input is not a 2D list
    """
    if not isinstance(family, list):
        raise AssertionError("family must be a list")
    
    if len(family) == 0:
        raise AssertionError("family cannot be empty")
    
    if not all(isinstance(row, list) for row in family):
        raise AssertionError("family must be a 2D list")
    
    # Get original shape
    rows = len(family)
    cols = len(family[0]) if rows > 0 else 0
    
    print(f"My shape is : ({rows}, {cols})")
    
    # Slice the array
    sliced = family[start:end]
    
    # Get new shape
    new_rows = len(sliced)
    new_cols = len(sliced[0]) if new_rows > 0 else 0
    
    print(f"My new shape is : ({new_rows}, {new_cols})")
    
    return sliced
