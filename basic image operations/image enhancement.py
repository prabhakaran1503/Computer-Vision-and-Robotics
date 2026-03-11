import cv2
import numpy as np

# Read the image
image = cv2.imread("murugar_images.jpg")  # Replace with your image file

# Function to adjust brightness
def adjust_brightness(image, alpha=1.0, beta=50):
    brightened = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)
    return brightened

# Function to apply blur
def apply_blur(image, ksize=(5,5)):
    blurred = cv2.GaussianBlur(image, ksize, 0)
    return blurred

# Apply brightness adjustment
bright_image = adjust_brightness(image, alpha=1.2, beta=50)

# Apply blur
blurred_image = apply_blur(bright_image, ksize=(7,7))

# Show images
cv2.imshow("Original Image", image)
cv2.imshow("Brightened Image", bright_image)
cv2.imshow("Blurred Image", blurred_image)

cv2.waitKey(0)
cv2.destroyAllWindows()