import cv2

img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is not None:
    cv2.imshow("my photo",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("img not load ")