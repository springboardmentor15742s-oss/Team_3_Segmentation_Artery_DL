import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


def preprocess_image(image_path):
    # Step 1: Check whether the file exists
    if not Path(image_path).is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Step 2: Load the image in grayscale
    image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)

    # Step 3: Check whether the image was loaded successfully
    if image is None:
        raise ValueError("The file could not be opened as an image.")

    # Step 4: Normalize pixel values to the range 0-255
    normalized = cv2.normalize(
        image, None, 0, 255, cv2.NORM_MINMAX
    )

    # Step 5: Reduce noise
    denoised = cv2.GaussianBlur(normalized, (3, 3), 0)

    # Step 6: Improve contrast
    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )
    enhanced = clahe.apply(denoised)

    # Step 7: Return the original and processed images
    return image, normalized, denoised, enhanced


if __name__ == "__main__":
    original, normalized, denoised, enhanced = preprocess_image(
        "sample_image.png"
    )

    print("Preprocessing completed successfully!")
    print("Original image shape:", original.shape)
    print("Normalized image shape:", normalized.shape)
    print("Denoised image shape:", denoised.shape)
    print("Enhanced image shape:", enhanced.shape)

    images = [
        original,
        normalized,
        denoised,
        enhanced
    ]

    titles = [
        "Original Image",
        "Normalized Image",
        "Noise Reduced",
        "Contrast Enhanced"
    ]

    plt.figure(figsize=(12, 4))

    for i, image in enumerate(images):
        plt.subplot(1, 4, i + 1)
        plt.imshow(image, cmap="gray")
        plt.title(titles[i])
        plt.axis("off")

    plt.tight_layout()
    plt.show()