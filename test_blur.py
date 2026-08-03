import cv2
from quality_assessment import check_blur

image = cv2.imread("test_dataset/good/good_01.png")

if image is None:
    print("Image not found!")
else:
    result = check_blur(image)
    print(result)