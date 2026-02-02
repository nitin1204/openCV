import cv2
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
Gaussian_Blur = cv2.GaussianBlur(img,(7,7),1)
cv2.imshow("original img",img)
cv2.imshow("Gaussian Blur img",Gaussian_Blur)
cv2.waitKey(0)
cv2.destroyAllWindows()