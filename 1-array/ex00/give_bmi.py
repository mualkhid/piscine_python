def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
    """
    Calculate BMI values from height and weight lists.
    
    Args:
        height: List of heights in meters
        weight: List of weights in kilograms
    
    Returns:
        List of BMI values
    
    Raises:
        AssertionError: If lists are different sizes or contain non-numeric values
    """
    if len(height) != len(weight):
        raise AssertionError("height and weight must have the same length")
    
    for h in height:
        if not isinstance(h, (int, float)):
            raise AssertionError("height list must contain only int or float")
    
    for w in weight:
        if not isinstance(w, (int, float)):
            raise AssertionError("weight list must contain only int or float")
    
    return [w / (h * h) for h, w in zip(height, weight)]


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Apply a limit to a list of BMI values.
    
    Args:
        bmi: List of BMI values
        limit: The limit threshold
    
    Returns:
        List of booleans (True if BMI >= limit)
    """
    return [b >= limit for b in bmi]
