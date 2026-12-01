import cv2
import numpy as np

# Create a simple grayscale sample image
image = np.zeros((256, 256), dtype=np.uint8)

# Add a few bright structures
cv2.circle(image, (128, 128), 60, 100, -1)
cv2.circle(image, (128, 128), 30, 180, -1)

# Add small variations to simulate image noise
noise = np.random.normal(0, 10, image.shape)

image = np.clip(
    image.astype(np.float32) + noise,
    0,
    255
).astype(np.uint8)

# Save the sample image
cv2.imwrite("sample_image.png", image)

print("Sample image created successfully!")