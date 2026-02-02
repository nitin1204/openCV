import cv2
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is not None:
    resize = cv2.resize(img,(300,300))
    cv2.imshow("orignal img",img)
    cv2.imshow("resize img ",resize)
    cv2.waitKey(0)
    cv2.destroyAllWindows
else:
    print("img not found")