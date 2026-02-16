import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """
    Load an image from a file path and return it as a numpy array.
    
    Args:
        path: Path to the image file (JPG or JPEG format)
    
    Returns:
        Numpy array containing the image pixels in RGB format
    
    Raises:
        AssertionError: If file format is not supported or file cannot be loaded
    """
    try:
        # Check file extension
        if not (path.lower().endswith('.jpg') or path.lower().endswith('.jpeg')):
            raise AssertionError(f"Unsupported image format. Please use JPG or JPEG.")
        
        # Load image
        img = Image.open(path)
        
        # Convert to RGB if not already (handles RGBA, grayscale, etc.)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Convert to numpy array
        img_array = np.array(img)
        
        # Print shape information
        print(f"The shape of image is: {img_array.shape}")
        
        return img_array
    
    except FileNotFoundError:
        raise AssertionError(f"File not found: {path}")
    except Exception as e:
        raise AssertionError(f"Error loading image: {str(e)}")
