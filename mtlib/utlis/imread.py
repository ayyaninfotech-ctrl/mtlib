from PIL import Image
import numpy as np
import cv2

def load_image(img):
    if isinstance(img, str):
        return Image.open(img)

    elif isinstance(img, np.ndarray):
        # OpenCV BGR → RGB
        if len(img.shape) == 3:
            return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        return img

    return img