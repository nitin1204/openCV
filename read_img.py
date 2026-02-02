import cv2

img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")

if img is None:
    print("img not found")
else:
    print("img loaded successfully")
