import cv2 
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is not None:
    cropped = img[100:140,100:140]
    cv2.imshow("orignal img",img)
    cv2.imshow("cropped img",cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows
else:
    print("img not found")