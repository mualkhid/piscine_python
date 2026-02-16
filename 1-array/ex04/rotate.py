import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def ft_transpose(array: np.ndarray) -> np.ndarray:
    """
    Manually transpose a 2D array without using numpy's transpose method.
    
    Args:
        array: 2D numpy array to transpose
    
    Returns:
        Manually transposed 2D array
    """
    rows = len(array)
    cols = len(array[0]) if rows > 0 else 0
    
    # Create new transposed array
    transposed = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(array[i][j])
        transposed.append(new_row)
    
    return np.array(transposed)


def main():
    """
    Load image, extract square region, and transpose it manually.
    """
    try:
        # Load the image
        img = ft_load("animal.jpeg")
        
        # Print the entire image array (truncated in actual output)
        print(img)
        
        # Extract a square region [100:500, 300:700] = 400x400
        # Take only the first channel (grayscale)
        square_region = img[100:500, 300:700, 0]
        
        # Print shape after extracting square region
        print(f"New shape after slicing: {square_region.shape}")
        
        # Manually transpose the square region
        transposed = ft_transpose(square_region)
        
        # Print shape after transpose
        print(f"New shape after Transpose: {transposed.shape}")
        
        # Print the transposed array
        print(transposed)
        
        # Display the transposed image
        plt.imshow(transposed, cmap='gray')
        plt.show()
        
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
