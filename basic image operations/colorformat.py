import cv2

# Load the image
image = cv2.imread("murugar_images.jpg")   # Replace with your image file name

# Check if image loaded successfully
if image is None:
    print("Error: Image not found.")
else:
    # Convert to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Display the grayscale image
    cv2.imshow("Grayscale Image", gray_image)

    # Wait for a key press
    cv2.waitKey(0)

    # Close all OpenCV windows
    cv2.destroyAllWindows()