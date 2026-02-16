import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def main():
    """
    Load an image, zoom into a region, and display information.
    """
    try:
        # Load the image
        img = ft_load("animal.jpeg")
        
        # Print the entire image array (truncated in actual output)
        print(img)
        
        # Define zoom region: slice [100:500, 300:700] to get 400x400 region
        # Extract a single channel to reduce dimensions
        zoomed = img[100:500, 300:700, 0]
        
        # Print shape after slicing
        print(f"New shape after slicing: {zoomed.shape}")
        
        # Print the zoomed region
        print(zoomed)
        
        # Display the image
        plt.imshow(img, cmap='gray')
        plt.show()
        
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
