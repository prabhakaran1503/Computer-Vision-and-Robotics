import cv2
import numpy as np

# Read the image in grayscale
image = cv2.imread("murugar_images.jpg", cv2.IMREAD_GRAYSCALE)

# Apply Discrete Fourier Transform (DFT)
dft = cv2.dft(np.float32(image), flags=cv2.DFT_COMPLEX_OUTPUT)

# Shift zero frequency component to center
dft_shift = np.fft.fftshift(dft)

# Calculate magnitude spectrum
magnitude_spectrum = 20 * np.log(cv2.magnitude(dft_shift[:, :, 0], dft_shift[:, :, 1]))

# Inverse shift
dft_shift_inv = np.fft.ifftshift(dft_shift)

# Reconstruct image using inverse DFT
img_reconstructed = cv2.idft(dft_shift_inv)
img_reconstructed = cv2.magnitude(img_reconstructed[:, :, 0], img_reconstructed[:, :, 1])

# Normalize images for display
magnitude_spectrum = cv2.normalize(magnitude_spectrum, None, 0, 255, cv2.NORM_MINMAX)
img_reconstructed = cv2.normalize(img_reconstructed, None, 0, 255, cv2.NORM_MINMAX)

# Convert to uint8
magnitude_spectrum = np.uint8(magnitude_spectrum)
img_reconstructed = np.uint8(img_reconstructed)

# Display results
cv2.imshow("Original Image", image)
cv2.imshow("Fourier Magnitude Spectrum", magnitude_spectrum)
cv2.imshow("Reconstructed Image", img_reconstructed)

cv2.waitKey(0)
cv2.destroyAllWindows()