import cv2

img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")

if img is not None:
    success = cv2.imwrite("img.jpg",img)
    if success :
        print("img save succesfully as img.jpg")
    else:
        print("failure to img save")
else:
    print("img not found")