import cv2
import numpy as np

# Read the image
image = cv2.imread("murugar_images.jpg")   # Replace with your image file

# Apply different filters
gaussian_blur = cv2.GaussianBlur(image, (5, 5), 0)
median_blur = cv2.medianBlur(image, 5)
mean_blur = cv2.blur(image, (5, 5))

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Gaussian Blur", gaussian_blur)
cv2.imshow("Median Blur", median_blur)
cv2.imshow("Mean (Box) Filter", mean_blur)

cv2.waitKey(0)
cv2.destroyAllWindows()