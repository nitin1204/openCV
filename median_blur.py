import cv2
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
median_blur = cv2.medianBlur(img,5)
cv2.imshow("original img",img)
cv2.imshow("median blur img",median_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()